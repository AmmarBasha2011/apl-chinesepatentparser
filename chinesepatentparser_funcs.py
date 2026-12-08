"""مولّد تلقائياً — مكتبة chinesepatentparser لـ APL.

مكتبة chinesepatentparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ChinesePatentParser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHINESEPATENTPARSER_FUNCS = {
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير": "ChinesePatentParser.patent_parser.PatentParser",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_بدف_ملف": "ChinesePatentParser.patent_parser.PatentParser.parse_pdf_file",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_ديسكريبتيون_سوبسيكتيونس": "ChinesePatentParser.patent_parser.PatentParser.parse_description_subsections",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_كونتينت": "ChinesePatentParser.patent_parser.PatentParser.parse_content",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_كان_يجنور": "ChinesePatentParser.patent_parser.PatentParser.can_ignore",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_ديسكريبتيون": "ChinesePatentParser.patent_parser.PatentParser.extract_description",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_كليمس": "ChinesePatentParser.patent_parser.PatentParser.extract_claims",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_مجرد": "ChinesePatentParser.patent_parser.PatentParser.extract_abstract",
    "تشينيس_باتينت_بارسير_باتينت_بارسير_مين": "ChinesePatentParser.patent_parser.main",
    "تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات": "ChinesePatentParser.patent_template.PatentTemplate",
    "تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات_جلب_سوبسيكتيون_ريجيكس_مابينج": "ChinesePatentParser.patent_template.PatentTemplate.get_subsection_regex_mapping",
    "تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات_جلب_سيكتيون_ريجيكس_مابينج": "ChinesePatentParser.patent_template.PatentTemplate.get_section_regex_mapping",
    "تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك": "ChinesePatentParser.patent_instance.PatentInstance",
    "تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_إلى_جسون": "ChinesePatentParser.patent_instance.PatentInstance.to_json",
    "تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_جلب_ورك_نص": "ChinesePatentParser.patent_instance.PatentInstance.get_orc_text",
    "تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_ضبط_وكر_نص": "ChinesePatentParser.patent_instance.PatentInstance.set_ocr_text",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير": "ChinesePatentParser.general_parser.GeneralParser",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_أضف_سيكتيون": "ChinesePatentParser.general_parser.GeneralParser.add_section",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_جلب_كلين_نص": "ChinesePatentParser.general_parser.GeneralParser.get_clean_text",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_قسّم_سيكتيونس": "ChinesePatentParser.general_parser.GeneralParser.split_sections",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_كان_يجنور": "ChinesePatentParser.general_parser.GeneralParser.can_ignore",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_يكستراكت_عناصر_حسب_ريجيكس": "ChinesePatentParser.general_parser.GeneralParser.extract_items_by_regex",
    "تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_يكستراكت_نص_فروم_بدف": "ChinesePatentParser.general_parser.GeneralParser.extract_text_from_pdf",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس": "ChinesePatentParser.simple_bidict.SimpleBiDict",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_أضف": "ChinesePatentParser.simple_bidict.SimpleBiDict.add",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_جلب_حسب_قيمة": "ChinesePatentParser.simple_bidict.SimpleBiDict.get_by_value",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_جلب_حسب_مفتاح": "ChinesePatentParser.simple_bidict.SimpleBiDict.get_by_key",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_ديل_حسب_قيمة": "ChinesePatentParser.simple_bidict.SimpleBiDict.del_by_value",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_ديل_حسب_مفتاح": "ChinesePatentParser.simple_bidict.SimpleBiDict.del_by_key",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_قيم": "ChinesePatentParser.simple_bidict.SimpleBiDict.values",
    "تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_مفاتيح": "ChinesePatentParser.simple_bidict.SimpleBiDict.keys",
}

CHINESEPATENTPARSER_CONSTS = {
}

IMPORT_MODULES = ['ChinesePatentParser', 'ChinesePatentParser.general_parser', 'ChinesePatentParser.patent_instance', 'ChinesePatentParser.patent_parser', 'ChinesePatentParser.patent_template', 'ChinesePatentParser.simple_bidict']
IMPORT_CHECK = r"(?<![\w.])(?:ChinesePatentParser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHINESEPATENTPARSER_HELP = [
    "# chinesepatentparser - مكتبة chinesepatentparser للغة APL",
]

_CHINESEPATENTPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chinesepatentparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHINESEPATENTPARSER_CONSTS:
        return CHINESEPATENTPARSER_CONSTS[word]
    if word in CHINESEPATENTPARSER_FUNCS:
        return CHINESEPATENTPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHINESEPATENTPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHINESEPATENTPARSER_TOKEN.sub(_chinesepatentparser_replace, text)
