"""مولّد تلقائياً — مكتبة lat_lon_parser لـ APL.

مكتبة lat_lon_parser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lat_lon_parser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LAT_LON_PARSER_FUNCS = {
    "لات_لون_بارسير_بارسير_بارس": "lat_lon_parser.parser.parse",
    "لات_لون_بارسير_لات_لونج_إلى_ديج_أدنى": "lat_lon_parser.lat_long.to_deg_min",
    "لات_لون_بارسير_لات_لونج_إلى_ديج_أدنى_سيك": "lat_lon_parser.lat_long.to_deg_min_sec",
    "لات_لون_بارسير_لات_لونج_إلى_ديك_ديج": "lat_lon_parser.lat_long.to_dec_deg",
    "لات_لون_بارسير_لات_لونج_إلى_نص": "lat_lon_parser.lat_long.to_str",
    "لات_لون_بارسير_لات_لونج_إلى_نص_ديج_أدنى": "lat_lon_parser.lat_long.to_str_deg_min",
    "لات_لون_بارسير_لات_لونج_إلى_نص_ديج_أدنى_سيك": "lat_lon_parser.lat_long.to_str_deg_min_sec",
    "لات_لون_بارسير_لات_لونج_إلى_نص_ديك_ديج": "lat_lon_parser.lat_long.to_str_dec_deg",
}

LAT_LON_PARSER_CONSTS = {
}

IMPORT_MODULES = ['lat_lon_parser', 'lat_lon_parser.lat_long', 'lat_lon_parser.parser']
IMPORT_CHECK = r"(?<![\w.])(?:lat_lon_parser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LAT_LON_PARSER_HELP = [
    "# lat_lon_parser - مكتبة lat_lon_parser للغة APL",
]

_LAT_LON_PARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lat_lon_parser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LAT_LON_PARSER_CONSTS:
        return LAT_LON_PARSER_CONSTS[word]
    if word in LAT_LON_PARSER_FUNCS:
        return LAT_LON_PARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LAT_LON_PARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LAT_LON_PARSER_TOKEN.sub(_lat_lon_parser_replace, text)
