"""Optional first-install renderer. Inputs and outputs are in memory; no I/O.

This prepares proposed Markdown only. It does not inspect or create a folder,
grant permissions, authenticate a source, or establish a verified setup.
"""
import re
import string
import unicodedata


def literal(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError('Nonblank one-line text required')
    for c in value:
        if unicodedata.category(c) == 'Cc' or c in '\u2028\u2029':
            raise ValueError('Control or line separator in scalar')
        if 0x202A <= ord(c) <= 0x202E or 0x2066 <= ord(c) <= 0x2069:
            raise ValueError(f'Directional control unsupported: U+{ord(c):04X}')
    if any(c in value for c in '\u061c\u200e\u200f'):
        codes = ', '.join(f'U+{ord(c):04X}' for c in value if c in '\u061c\u200e\u200f')
        raise ValueError('Ambiguous direction marks require owner representation: ' + codes)
    if value.startswith(' ') or value.endswith(' ') or '  ' in value:
        raise ValueError('Edge/repeated spaces require an owner-approved faithful representation')
    if '{{' in value or '}}' in value:
        raise ValueError('Template delimiters in scalar')
    return ''.join('\\' + c if c in string.punctuation else c for c in value)


def slug(value):
    reserved = {'CON', 'PRN', 'AUX', 'NUL', *(f'COM{i}' for i in range(1, 10)),
                *(f'LPT{i}' for i in range(1, 10))}
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', value) or value.upper() in reserved:
        raise ValueError('Safe single-component project slug required')
    return value


def prepare(templates, rules, policy, register_template, values, existing=None):
    """Return a preview, preserving any existing input without template replacement.

    Supplying existing content never approves attachment or reads. The caller
    owns source selection, consent, actual target checks and all file operations.
    """
    if existing is not None:
        return {'disposition': 'EXISTING_PRESERVED', 'existing': existing,
                'files': {}, 'canonical_write': False, 'setup_verified': False}
    fields = ('PROJECT_NAME', 'OBJECTIVE', 'SOURCE_REF', 'HOST', 'ROOT', 'BRAIN_LABEL', 'OWNER_REQUIREMENTS')
    rendered = {k: literal(values.get(k)) for k in fields}
    rendered['PROJECT_SLUG'] = slug(values.get('PROJECT_SLUG'))
    if register_template.count('{{PROJECT_NAME}}') != 1:
        raise ValueError('Unexpected register template shape; not source approval')
    rendered.update(SECOND_BRAIN_RULES=rules.rstrip('\n'),
                    ANTI_DRIFT_POLICY=policy.rstrip('\n'),
                    ANTIDRIFT_REGISTER=register_template.replace('{{PROJECT_NAME}}', rendered['PROJECT_NAME']).rstrip('\n'))
    blocks = re.findall(r'^### File: ([^\n]+)\n~~~~markdown\n(.*?)\n~~~~$', templates, re.M | re.S)
    if len(blocks) != 13:
        raise ValueError('Expected 13 complete file blocks')
    def expand(s):
        return re.sub(r'\{\{([A-Z_]+)\}\}', lambda m: rendered[m[1]], s)
    files = {}
    for name, body in blocks:
        name, body = expand(name), expand(body) + '\n'
        if name.startswith(('/', '\\')) or '\\' in name or ':' in name or any(p in ('', '.', '..') for p in name.split('/')):
            raise ValueError('Unsafe preview path')
        if name in files or not name.endswith('.md') or re.search(r'\{\{[A-Z_]+\}\}', body):
            raise ValueError('Duplicate path, wrong type or unresolved token')
        files[name] = body.encode('utf-8')
    return {'disposition': 'PREVIEW_ONLY', 'files': files,
            'canonical_write': False, 'setup_verified': False}
