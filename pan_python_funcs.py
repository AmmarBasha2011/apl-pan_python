"""مولّد تلقائياً — مكتبة pan_python لـ APL.

مكتبة pan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAN_PYTHON_FUNCS = {
    "بان_إعداد_بان_إعداد": "pan.config.PanConfig",
    "بان_إعداد_بان_إعداد_إعداد_بانوراما": "pan.config.PanConfig.config_panorama",
    "بان_إعداد_بان_إعداد_إعداد_فيرسيون": "pan.config.PanConfig.config_version",
    "بان_إعداد_بان_إعداد_إعداد_كسباثس": "pan.config.PanConfig.config_xpaths",
    "بان_إعداد_بان_إعداد_إعداد_مولتي_فسيس": "pan.config.PanConfig.config_multi_vsys",
    "بان_إعداد_بان_إعداد_بيثون": "pan.config.PanConfig.python",
    "بان_إعداد_بان_إعداد_خطأ": "pan.config.PanConfigError",
    "بان_إعداد_بان_إعداد_ضبط_كلي": "pan.config.PanConfig.set_cli",
    "بان_إعداد_بان_إعداد_فلات": "pan.config.PanConfig.flat",
    "بان_إعداد_بان_إعداد_كسمل": "pan.config.PanConfig.xml",
    "بان_افابي_بان_A_فابي": "pan.afapi.PanAFapi",
    "بان_افابي_بان_A_فابي_خطأ": "pan.afapi.PanAFapiError",
    "بان_افابي_ف_1_0_بان_A_فابي": "pan.afapi.v1_0.PanAFapi",
    "بان_افابي_ف_1_0_بان_A_فابي_تاج": "pan.afapi.v1_0.PanAFapi.tag",
    "بان_افابي_ف_1_0_بان_A_فابي_تاجس": "pan.afapi.v1_0.PanAFapi.tags",
    "بان_افابي_ف_1_0_بان_A_فابي_توب_تاجس_ريسولتس": "pan.afapi.v1_0.PanAFapi.top_tags_results",
    "بان_افابي_ف_1_0_بان_A_فابي_توب_تاجس_سيرتش": "pan.afapi.v1_0.PanAFapi.top_tags_search",
    "بان_افابي_ف_1_0_بان_A_فابي_توب_تاجس_سيرتش_ريسولتس": "pan.afapi.v1_0.PanAFapi.top_tags_search_results",
    "بان_افابي_ف_1_0_بان_A_فابي_ريكويست": "pan.afapi.v1_0.PanAFapiRequest",
    "بان_افابي_ف_1_0_بان_A_فابي_ريكويست_ريس_فور_ستاتوس": "pan.afapi.v1_0.PanAFapiRequest.raise_for_status",
    "بان_افابي_ف_1_0_بان_A_فابي_سامبليس_ريسولتس": "pan.afapi.v1_0.PanAFapi.samples_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سامبليس_سيرتش": "pan.afapi.v1_0.PanAFapi.samples_search",
    "بان_افابي_ف_1_0_بان_A_فابي_سامبليس_سيرتش_ريسولتس": "pan.afapi.v1_0.PanAFapi.samples_search_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيون": "pan.afapi.v1_0.PanAFapi.session",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_اجريجات_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_aggregate_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_اجريجات_سيرتش": "pan.afapi.v1_0.PanAFapi.sessions_aggregate_search",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_اجريجات_سيرتش_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_aggregate_search_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_سيرتش": "pan.afapi.v1_0.PanAFapi.sessions_search",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_سيرتش_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_search_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_هيستوجرام_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_histogram_results",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_هيستوجرام_سيرتش": "pan.afapi.v1_0.PanAFapi.sessions_histogram_search",
    "بان_افابي_ف_1_0_بان_A_فابي_سيسيونس_هيستوجرام_سيرتش_ريسولتس": "pan.afapi.v1_0.PanAFapi.sessions_histogram_search_results",
    "بان_افابي_ف_1_0_بان_A_فابي_عينة_اناليسيس": "pan.afapi.v1_0.PanAFapi.sample_analysis",
    "بان_افابي_ف_1_0_بان_A_فابي_يكسبورت": "pan.afapi.v1_0.PanAFapi.export",
    "بان_رك_بان_رك": "pan.rc.PanRc",
    "بان_رك_بان_رك_خطأ": "pan.rc.PanRcError",
    "بان_كسابي_بان_كسابي": "pan.xapi.PanXapi",
    "بان_كسابي_بان_كسابي_احذف": "pan.xapi.PanXapi.delete",
    "بان_كسابي_بان_كسابي_اد_هوك": "pan.xapi.PanXapi.ad_hoc",
    "بان_كسابي_بان_كسابي_بانوس_وقت": "pan.xapi.PanXapi.panos_time",
    "بان_كسابي_بان_كسابي_بكابيد_وقت": "pan.xapi.PanXapi.pcapid_time",
    "بان_كسابي_بان_كسابي_جلب": "pan.xapi.PanXapi.get",
    "بان_كسابي_بان_كسابي_خطأ": "pan.xapi.PanXapiError",
    "بان_كسابي_بان_كسابي_ريبورت": "pan.xapi.PanXapi.report",
    "بان_كسابي_بان_كسابي_رينام": "pan.xapi.PanXapi.rename",
    "بان_كسابي_بان_كسابي_سجل": "pan.xapi.PanXapi.log",
    "بان_كسابي_بان_كسابي_شو": "pan.xapi.PanXapi.show",
    "بان_كسابي_بان_كسابي_ضبط": "pan.xapi.PanXapi.set",
    "بان_كسابي_بان_كسابي_كسمل_روت": "pan.xapi.PanXapi.xml_root",
    "بان_كسابي_بان_كسابي_كسمل_نتيجة": "pan.xapi.PanXapi.xml_result",
    "بان_كسابي_بان_كسابي_كلون": "pan.xapi.PanXapi.clone",
    "بان_كسابي_بان_كسابي_كمد_كسمل": "pan.xapi.PanXapi.cmd_xml",
    "بان_كسابي_بان_كسابي_كوميت": "pan.xapi.PanXapi.commit",
    "بان_كسابي_بان_كسابي_كيجين": "pan.xapi.PanXapi.keygen",
    "بان_كسابي_بان_كسابي_موف": "pan.xapi.PanXapi.move",
    "بان_كسابي_بان_كسابي_مولتي_إعداد": "pan.xapi.PanXapi.multi_config",
    "بان_كسابي_بان_كسابي_وب": "pan.xapi.PanXapi.op",
    "بان_كسابي_بان_كسابي_وسير_يد": "pan.xapi.PanXapi.user_id",
    "بان_كسابي_بان_كسابي_وفيريد": "pan.xapi.PanXapi.override",
    "بان_كسابي_بان_كسابي_يديت": "pan.xapi.PanXapi.edit",
    "بان_كسابي_بان_كسابي_يكسبورت": "pan.xapi.PanXapi.export",
    "بان_كسابي_بان_كسابي_يمبورت_ملف": "pan.xapi.PanXapi.import_file",
    "بان_كوميت_بان_كوميت": "pan.commit.PanCommit",
    "بان_كوميت_بان_كوميت_بوليسي_اند_وبجيكتس_يكسكلوديد": "pan.commit.PanCommit.policy_and_objects_excluded",
    "بان_كوميت_بان_كوميت_ديفيك": "pan.commit.PanCommit.device",
    "بان_كوميت_بان_كوميت_ديفيك_اند_نيتورك_يكسكلوديد": "pan.commit.PanCommit.device_and_network_excluded",
    "بان_كوميت_بان_كوميت_ديفيك_جمّع": "pan.commit.PanCommit.device_group",
    "بان_كوميت_بان_كوميت_شاريد_وبجيكت_يكسكلوديد": "pan.commit.PanCommit.shared_object_excluded",
    "بان_كوميت_بان_كوميت_فاليدات": "pan.commit.PanCommit.validate",
    "بان_كوميت_بان_كوميت_فسيس": "pan.commit.PanCommit.vsys",
    "بان_كوميت_بان_كوميت_فورك": "pan.commit.PanCommit.force",
    "بان_كوميت_بان_كوميت_كمد": "pan.commit.PanCommit.cmd",
    "بان_كوميت_بان_كوميت_كوميت_كل": "pan.commit.PanCommit.commit_all",
    "بان_كوميت_بان_كوميت_ميرج_ويث_كانديدات": "pan.commit.PanCommit.merge_with_candidate",
    "بان_كوميت_بان_كوميت_نو_فسيس": "pan.commit.PanCommit.no_vsys",
    "بان_ليكابي_بان_ليكابي": "pan.licapi.PanLicapi",
    "بان_ليكابي_بان_ليكابي_خطأ": "pan.licapi.PanLicapiError",
    "بان_ليكابي_ف_1_بان_ليكابي": "pan.licapi.v1.PanLicapi",
    "بان_ليكابي_ف_1_بان_ليكابي_جلب": "pan.licapi.v1.PanLicapi.get",
    "بان_ليكابي_ف_1_بان_ليكابي_ريكويست": "pan.licapi.v1.PanLicapiRequest",
    "بان_ليكابي_ف_1_بان_ليكابي_ريكويست_ريس_فور_ستاتوس": "pan.licapi.v1.PanLicapiRequest.raise_for_status",
    "بان_ليكابي_ف_1_بان_ليكابي_عطّل": "pan.licapi.v1.PanLicapi.deactivate",
    "بان_ليكابي_ف_1_بان_ليكابي_فعّل": "pan.licapi.v1.PanLicapi.activate",
    "بان_هتب_بان_هتب": "pan.http.PanHttp",
    "بان_هتب_بان_هتب_خطأ": "pan.http.PanHttpError",
    "بان_هتب_بان_هتب_ريس_فور_ستاتوس": "pan.http.PanHttp.raise_for_status",
    "بان_هتب_بان_هتب_هتب_ريكويست": "pan.http.PanHttp.http_request",
    "بان_وفابي_بان_W_فابي": "pan.wfapi.PanWFapi",
    "بان_وفابي_بان_W_فابي_بكاب": "pan.wfapi.PanWFapi.pcap",
    "بان_وفابي_بان_W_فابي_تشانج_ريكويست": "pan.wfapi.PanWFapi.change_request",
    "بان_وفابي_بان_W_فابي_تيستفيل": "pan.wfapi.PanWFapi.testfile",
    "بان_وفابي_بان_W_فابي_خطأ": "pan.wfapi.PanWFapiError",
    "بان_وفابي_بان_W_فابي_ريبورت": "pan.wfapi.PanWFapi.report",
    "بان_وفابي_بان_W_فابي_سوبميت": "pan.wfapi.PanWFapi.submit",
    "بان_وفابي_بان_W_فابي_عينة": "pan.wfapi.PanWFapi.sample",
    "بان_وفابي_بان_W_فابي_فيرديكت": "pan.wfapi.PanWFapi.verdict",
    "بان_وفابي_بان_W_فابي_فيرديكتس": "pan.wfapi.PanWFapi.verdicts",
    "بان_وفابي_بان_W_فابي_فيرديكتس_تشانجيد": "pan.wfapi.PanWFapi.verdicts_changed",
    "بان_وفابي_بان_W_فابي_كسمل_روت": "pan.wfapi.PanWFapi.xml_root",
    "بان_وفابي_بان_W_فابي_ويب_ارتيفاكتس": "pan.wfapi.PanWFapi.web_artifacts",
    "بان_وفابي_كلاود_سل_كونتيكست": "pan.wfapi.cloud_ssl_context",
}

PAN_PYTHON_CONSTS = {
    "بان_إعداد_ديبوج1": "pan.config.DEBUG1",
    "بان_إعداد_ديبوج2": "pan.config.DEBUG2",
    "بان_إعداد_ديبوج3": "pan.config.DEBUG3",
    "بان_افابي_افتراضي_API_فيرسيون": "pan.afapi.DEFAULT_API_VERSION",
    "بان_افابي_ديبوج1": "pan.afapi.DEBUG1",
    "بان_افابي_ديبوج2": "pan.afapi.DEBUG2",
    "بان_افابي_ديبوج3": "pan.afapi.DEBUG3",
    "بان_افابي_ف_1_0_ديبوج1": "pan.afapi.v1_0.DEBUG1",
    "بان_افابي_ف_1_0_ديبوج2": "pan.afapi.v1_0.DEBUG2",
    "بان_افابي_ف_1_0_ديبوج3": "pan.afapi.v1_0.DEBUG3",
    "بان_ديبوج1": "pan.DEBUG1",
    "بان_ديبوج2": "pan.DEBUG2",
    "بان_ديبوج3": "pan.DEBUG3",
    "بان_رك_ديبوج1": "pan.rc.DEBUG1",
    "بان_رك_ديبوج2": "pan.rc.DEBUG2",
    "بان_رك_ديبوج3": "pan.rc.DEBUG3",
    "بان_كسابي_ديبوج1": "pan.xapi.DEBUG1",
    "بان_كسابي_ديبوج2": "pan.xapi.DEBUG2",
    "بان_كسابي_ديبوج3": "pan.xapi.DEBUG3",
    "بان_كوميت_ديبوج1": "pan.commit.DEBUG1",
    "بان_ليكابي_افتراضي_API_فيرسيون": "pan.licapi.DEFAULT_API_VERSION",
    "بان_ليكابي_ديبوج1": "pan.licapi.DEBUG1",
    "بان_ليكابي_ديبوج2": "pan.licapi.DEBUG2",
    "بان_ليكابي_ديبوج3": "pan.licapi.DEBUG3",
    "بان_ليكابي_ف_1_ديبوج1": "pan.licapi.v1.DEBUG1",
    "بان_ليكابي_ف_1_ديبوج2": "pan.licapi.v1.DEBUG2",
    "بان_ليكابي_ف_1_ديبوج3": "pan.licapi.v1.DEBUG3",
    "بان_وفابي_C2": "pan.wfapi.C2",
    "بان_وفابي_ERROR": "pan.wfapi.ERROR",
    "بان_وفابي_بيندينج": "pan.wfapi.PENDING",
    "بان_وفابي_بينيجن": "pan.wfapi.BENIGN",
    "بان_وفابي_جريوار": "pan.wfapi.GRAYWARE",
    "بان_وفابي_ديبوج1": "pan.wfapi.DEBUG1",
    "بان_وفابي_ديبوج2": "pan.wfapi.DEBUG2",
    "بان_وفابي_ديبوج3": "pan.wfapi.DEBUG3",
    "بان_وفابي_فيشينج": "pan.wfapi.PHISHING",
    "بان_وفابي_مالوار": "pan.wfapi.MALWARE",
    "بان_وفابي_ونكنون": "pan.wfapi.UNKNOWN",
    "بان_وفابي_ينفاليد": "pan.wfapi.INVALID",
}

IMPORT_MODULES = ['pan', 'pan.afapi', 'pan.afapi.v1_0', 'pan.commit', 'pan.config', 'pan.http', 'pan.licapi', 'pan.licapi.v1', 'pan.rc', 'pan.wfapi', 'pan.xapi']
IMPORT_CHECK = r"(?<![\w.])(?:pan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAN_PYTHON_HELP = [
    "# pan_python - مكتبة pan للغة APL",
]

_PAN_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pan_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAN_PYTHON_CONSTS:
        return PAN_PYTHON_CONSTS[word]
    if word in PAN_PYTHON_FUNCS:
        return PAN_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAN_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAN_PYTHON_TOKEN.sub(_pan_python_replace, text)
