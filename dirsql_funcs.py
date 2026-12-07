"""مولّد تلقائياً — مكتبة dirsql لـ APL.

مكتبة dirsql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dirsql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIRSQL_FUNCS = {
    "ديرسقل_ريسولف_كونفيجس_يكستينسيون_سبيكس_ريسولف_كونفيجس_يكستينسيون_سبيكس": "dirsql.resolve_configs_extension_specs.resolve_configs_extension_specs",
    "ديرسقل_ريسولف_يكستينسيون_ريسولف_يكستينسيون_مسار": "dirsql.resolve_extension.resolve_extension_path",
    "ديرسقل_كلي_أدرج_أعلام_أدرج_أعلام": "dirsql.cli.insert_flags.insert_flags",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ديسكوفيري_ديسابليد_ديسكوفيري_ديسابليد": "dirsql.cli.discover_plugins.discovery_disabled.discovery_disabled",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ديسكوفيريد_فراجمينتس_ديسكوفيريد_فراجمينتس": "dirsql.cli.discover_plugins.discovered_fragments.discovered_fragments",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_فراجمينت_مسار_فراجمينت_مسار": "dirsql.cli.discover_plugins.fragment_path.fragment_path",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ويث_ديسكوفيريد_بلوجينس_ويث_ديسكوفيريد_بلوجينس": "dirsql.cli.discover_plugins.with_discovered_plugins.with_discovered_plugins",
    "ديرسقل_كلي_ريسولف_إعداد_يكستينسيونس_ويث_ريسولفيد_يكستينسيونس": "dirsql.cli.resolve_config_extensions.with_resolved_extensions",
    "ديرسقل_كلي_مين_كيب_سيجينت_فاتال": "dirsql.cli.main.keep_sigint_fatal",
    "ديرسقل_كلي_مين_مين": "dirsql.cli.main.main",
}

DIRSQL_CONSTS = {
    "ديرسقل_كلي_أدرج_أعلام_END_OF_خيارات": "dirsql.cli.insert_flags.END_OF_OPTIONS",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ديسكوفيري_ديسابليد_NO_بلوجين_ENV": "dirsql.cli.discover_plugins.discovery_disabled.NO_PLUGIN_ENV",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ديسكوفيري_ديسابليد_NO_بلوجين_FLAG": "dirsql.cli.discover_plugins.discovery_disabled.NO_PLUGIN_FLAG",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ديسكوفيريد_فراجمينتس_ENTRY_POINT_GROUP": "dirsql.cli.discover_plugins.discovered_fragments.ENTRY_POINT_GROUP",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_فراجمينت_مسار_فراجمينت_NAME": "dirsql.cli.discover_plugins.fragment_path.FRAGMENT_NAME",
    "ديرسقل_كلي_ديسكوفير_بلوجينس_ويث_ديسكوفيريد_بلوجينس_NO_بلوجين_FLAG": "dirsql.cli.discover_plugins.with_discovered_plugins.NO_PLUGIN_FLAG",
}

IMPORT_MODULES = ['dirsql', 'dirsql.cli.discover_plugins.discovered_fragments', 'dirsql.cli.discover_plugins.discovery_disabled', 'dirsql.cli.discover_plugins.fragment_path', 'dirsql.cli.discover_plugins.with_discovered_plugins', 'dirsql.cli.insert_flags', 'dirsql.cli.main', 'dirsql.cli.resolve_config_extensions', 'dirsql.resolve_configs_extension_specs', 'dirsql.resolve_extension']
IMPORT_CHECK = r"(?<![\w.])(?:dirsql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIRSQL_HELP = [
    "# dirsql - مكتبة dirsql للغة APL",
]

_DIRSQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dirsql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIRSQL_CONSTS:
        return DIRSQL_CONSTS[word]
    if word in DIRSQL_FUNCS:
        return DIRSQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIRSQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIRSQL_TOKEN.sub(_dirsql_replace, text)
