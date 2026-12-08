# مكتبة chinesepatentparser للغة APL

مكتبة chinesepatentparser للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ChinesePatentParser`.

## التثبيت

```
عمار مكتبة تحميل chinesepatentparser
```

أو من داخل مشروعك:

```apl
استورد ChinesePatentParser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ChinesePatentParser`، فلازم تكون متسطبة:

```
pip install ChinesePatentParser
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير` | `ChinesePatentParser.patent_parser.PatentParser` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_بدف_ملف` | `ChinesePatentParser.patent_parser.PatentParser.parse_pdf_file` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_ديسكريبتيون_سوبسيكتيونس` | `ChinesePatentParser.patent_parser.PatentParser.parse_description_subsections` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_بارس_كونتينت` | `ChinesePatentParser.patent_parser.PatentParser.parse_content` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_كان_يجنور` | `ChinesePatentParser.patent_parser.PatentParser.can_ignore` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_ديسكريبتيون` | `ChinesePatentParser.patent_parser.PatentParser.extract_description` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_كليمس` | `ChinesePatentParser.patent_parser.PatentParser.extract_claims` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_باتينت_بارسير_يكستراكت_مجرد` | `ChinesePatentParser.patent_parser.PatentParser.extract_abstract` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_بارسير_مين` | `ChinesePatentParser.patent_parser.main` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات` | `ChinesePatentParser.patent_template.PatentTemplate` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات_جلب_سوبسيكتيون_ريجيكس_مابينج` | `ChinesePatentParser.patent_template.PatentTemplate.get_subsection_regex_mapping` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_تيمبلات_باتينت_تيمبلات_جلب_سيكتيون_ريجيكس_مابينج` | `ChinesePatentParser.patent_template.PatentTemplate.get_section_regex_mapping` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك` | `ChinesePatentParser.patent_instance.PatentInstance` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_إلى_جسون` | `ChinesePatentParser.patent_instance.PatentInstance.to_json` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_جلب_ورك_نص` | `ChinesePatentParser.patent_instance.PatentInstance.get_orc_text` | دالة |
| `تشينيس_باتينت_بارسير_باتينت_ينستانك_باتينت_ينستانك_ضبط_وكر_نص` | `ChinesePatentParser.patent_instance.PatentInstance.set_ocr_text` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير` | `ChinesePatentParser.general_parser.GeneralParser` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_أضف_سيكتيون` | `ChinesePatentParser.general_parser.GeneralParser.add_section` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_جلب_كلين_نص` | `ChinesePatentParser.general_parser.GeneralParser.get_clean_text` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_قسّم_سيكتيونس` | `ChinesePatentParser.general_parser.GeneralParser.split_sections` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_كان_يجنور` | `ChinesePatentParser.general_parser.GeneralParser.can_ignore` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_يكستراكت_عناصر_حسب_ريجيكس` | `ChinesePatentParser.general_parser.GeneralParser.extract_items_by_regex` | دالة |
| `تشينيس_باتينت_بارسير_جينيرال_بارسير_جينيرال_بارسير_يكستراكت_نص_فروم_بدف` | `ChinesePatentParser.general_parser.GeneralParser.extract_text_from_pdf` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس` | `ChinesePatentParser.simple_bidict.SimpleBiDict` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_أضف` | `ChinesePatentParser.simple_bidict.SimpleBiDict.add` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_جلب_حسب_قيمة` | `ChinesePatentParser.simple_bidict.SimpleBiDict.get_by_value` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_جلب_حسب_مفتاح` | `ChinesePatentParser.simple_bidict.SimpleBiDict.get_by_key` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_ديل_حسب_قيمة` | `ChinesePatentParser.simple_bidict.SimpleBiDict.del_by_value` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_ديل_حسب_مفتاح` | `ChinesePatentParser.simple_bidict.SimpleBiDict.del_by_key` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_قيم` | `ChinesePatentParser.simple_bidict.SimpleBiDict.values` | دالة |
| `تشينيس_باتينت_بارسير_سيمبل_بيديكت_سيمبل_بي_قاموس_مفاتيح` | `ChinesePatentParser.simple_bidict.SimpleBiDict.keys` | دالة |
