"""مولّد تلقائياً — مكتبة bullshit_detector لـ APL.

مكتبة bullshit_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bullshit_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BULLSHIT_DETECTOR_FUNCS = {
    "بولشيت_ديتيكتور_ب_تشيكير_تشيك_ب_قيمة": "bullshit_detector.p_checker.check_p_value",
    "بولشيت_ديتيكتور_بابير_سكرينينج_تشيك_اوثور": "bullshit_detector.paper_screening.check_author",
    "بولشيت_ديتيكتور_بابير_سكرينينج_تشيك_جاورنال": "bullshit_detector.paper_screening.check_journal",
    "بولشيت_ديتيكتور_بابير_سكرينينج_تشيك_ريتراكتيون": "bullshit_detector.paper_screening.check_retraction",
    "بولشيت_ديتيكتور_بوير_اتشيفيد_بوير": "bullshit_detector.power.achieved_power",
    "بولشيت_ديتيكتور_بوير_بوير_كورف": "bullshit_detector.power.power_curve",
    "بولشيت_ديتيكتور_بوير_ريكويريد_ن": "bullshit_detector.power.required_n",
    "بولشيت_ديتيكتور_جريمير_ا_جريمير": "bullshit_detector.grimmer.a_grimmer",
    "بولشيت_ديتيكتور_دك_كلوستير_دك_ماتريكس": "bullshit_detector.dc_cluster.dc_matrix",
    "بولشيت_ديتيكتور_دك_كلوستير_ديست_كور": "bullshit_detector.dc_cluster.dist_corr",
    "بولشيت_ديتيكتور_دك_كلوستير_يفيكتيف_ك": "bullshit_detector.dc_cluster.effective_k",
    "بولشيت_ديتيكتور_ريبرودوسيبيليتي_بوتستراب_بروبورتيون": "bullshit_detector.reproducibility.bootstrap_proportion",
    "بولشيت_ديتيكتور_ريبرودوسيبيليتي_خطأ_علم": "bullshit_detector.reproducibility.error_flag",
    "بولشيت_ديتيكتور_ريدوندانسي_ريدوندانسي_اناليسيس": "bullshit_detector.redundancy.redundancy_analysis",
    "بولشيت_ديتيكتور_ريدوندانسي_سوجيست_ريموفال": "bullshit_detector.redundancy.suggest_removal",
    "بولشيت_ديتيكتور_سبورياوس_P_سبورياوس": "bullshit_detector.spurious.P_spurious",
    "بولشيت_ديتيكتور_سبورياوس_ر_كريت": "bullshit_detector.spurious.r_crit",
    "بولشيت_ديتيكتور_سبورياوس_كونف_صحيح": "bullshit_detector.spurious.conf_int",
    "بولشيت_ديتيكتور_ليفيراج_ديستانك_كوريلاتيون_تيست": "bullshit_detector.leverage.distance_correlation_test",
    "بولشيت_ديتيكتور_ليفيراج_ينفلوينك_بلوت": "bullshit_detector.leverage.influence_plot",
    "بولشيت_ديتيكتور_هاركينج_بريكبوينت_سي_ويدث": "bullshit_detector.harking.breakpoint_ci_width",
    "بولشيت_ديتيكتور_هاركينج_تشيك_بريكبوينت": "bullshit_detector.harking.check_breakpoint",
    "بولشيت_ديتيكتور_هاركينج_سوماريس_بريكبوينت": "bullshit_detector.harking.summarise_breakpoint",
}

BULLSHIT_DETECTOR_CONSTS = {
}

IMPORT_MODULES = ['bullshit_detector', 'bullshit_detector.dc_cluster', 'bullshit_detector.grimmer', 'bullshit_detector.harking', 'bullshit_detector.leverage', 'bullshit_detector.p_checker', 'bullshit_detector.paper_screening', 'bullshit_detector.power', 'bullshit_detector.redundancy', 'bullshit_detector.reproducibility', 'bullshit_detector.spurious']
IMPORT_CHECK = r"(?<![\w.])(?:bullshit_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BULLSHIT_DETECTOR_HELP = [
    "# bullshit_detector - مكتبة bullshit_detector للغة APL",
]

_BULLSHIT_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bullshit_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BULLSHIT_DETECTOR_CONSTS:
        return BULLSHIT_DETECTOR_CONSTS[word]
    if word in BULLSHIT_DETECTOR_FUNCS:
        return BULLSHIT_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BULLSHIT_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BULLSHIT_DETECTOR_TOKEN.sub(_bullshit_detector_replace, text)
