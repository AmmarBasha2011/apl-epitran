"""مولّد تلقائياً — مكتبة epitran لـ APL.

مكتبة epitran للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية epitran، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPITRAN_FUNCS = {
    "يبيتران_باكوف_باكوف": "epitran.backoff.Backoff",
    "يبيتران_باكوف_باكوف_ترانس_قائمة": "epitran.backoff.Backoff.trans_list",
    "يبيتران_باكوف_باكوف_ترانسليتيرات": "epitran.backoff.Backoff.transliterate",
    "يبيتران_باكوف_باكوف_كسامبا_قائمة": "epitran.backoff.Backoff.xsampa_list",
    "يبيتران_بروسيسور_بر_بوست_بروسيسور": "epitran.ppprocessor.PrePostProcessor",
    "يبيتران_بروسيسور_بر_بوست_بروسيسور_بروسيس": "epitran.ppprocessor.PrePostProcessor.process",
    "يبيتران_بونكنورم_بونك_نورم": "epitran.puncnorm.PuncNorm",
    "يبيتران_بونكنورم_بونك_نورم_نورم": "epitran.puncnorm.PuncNorm.norm",
    "يبيتران_تير_2_ب_تير_2_PP": "epitran.tir2pp.Tir2PP",
    "يبيتران_تير_2_ب_تير_2_PP_ابلي": "epitran.tir2pp.Tir2PP.apply",
    "يبيتران_دونلود_أساس_دير": "epitran.download.base_dir",
    "يبيتران_دونلود_سيديكت": "epitran.download.cedict",
    "يبيتران_دونلود_ك_كانتو": "epitran.download.cc_canto",
    "يبيتران_دونلود_وبينديكت_جا": "epitran.download.opendict_ja",
    "يبيتران_ديكتفيرست_قاموس_أول": "epitran.dictfirst.DictFirst",
    "يبيتران_ديكتفيرست_قاموس_أول_ترانسليتيرات": "epitran.dictfirst.DictFirst.transliterate",
    "يبيتران_روليس_رول_ملف_خطأ": "epitran.rules.RuleFileError",
    "يبيتران_روليس_روليس": "epitran.rules.Rules",
    "يبيتران_روليس_روليس_ابلي": "epitran.rules.Rules.apply",
    "يبيتران_روليس_لاشيء_2_نص": "epitran.rules.none2str",
    "يبيتران_ريرومانيز_ري_رومانيزير": "epitran.reromanize.ReRomanizer",
    "يبيتران_ريرومانيز_ري_رومانيزير_ريرومانيز": "epitran.reromanize.ReRomanizer.reromanize",
    "يبيتران_ريرومانيز_ري_رومانيزير_ريرومانيز_يبا": "epitran.reromanize.ReRomanizer.reromanize_ipa",
    "يبيتران_سباك_سباك": "epitran.space.Space",
    "يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس": "epitran.stripdiacritics.StripDiacritics",
    "يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس_بروسيس": "epitran.stripdiacritics.StripDiacritics.process",
    "يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس_ستريب_سبيسيفيد_دياكريتيكس": "epitran.stripdiacritics.StripDiacritics.strip_specified_diacritics",
    "يبيتران_سيديكت_CE_قاموس_تري": "epitran.cedict.CEDictTrie",
    "يبيتران_سيديكت_CE_قاموس_تري_الأطول_بريفيكس": "epitran.cedict.CEDictTrie.longest_prefix",
    "يبيتران_سيديكت_CE_قاموس_تري_بريفيكسيس": "epitran.cedict.CEDictTrie.prefixes",
    "يبيتران_سيديكت_CE_قاموس_تري_توكينيز": "epitran.cedict.CEDictTrie.tokenize",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس": "epitran.cedict.CEDictTrieForJapanese",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_الأطول_بريفيكس": "epitran.cedict.CEDictTrieForJapanese.longest_prefix",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_بريفيكسيس": "epitran.cedict.CEDictTrieForJapanese.prefixes",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_توكينيز": "epitran.cedict.CEDictTrieForJapanese.tokenize",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_يملك_مفتاح": "epitran.cedict.CEDictTrieForJapanese.has_key",
    "يبيتران_سيديكت_CE_قاموس_تري_فور_كانتونيس": "epitran.cedict.CEDictTrieForCantonese",
    "يبيتران_سيديكت_CE_قاموس_تري_يملك_مفتاح": "epitran.cedict.CEDictTrie.has_key",
    "يبيتران_سيمبل_سيمبل_يبيتران": "epitran.simple.SimpleEpitran",
    "يبيتران_سيمبل_سيمبل_يبيتران_اعكس_ترانسليتيرات": "epitran.simple.SimpleEpitran.reverse_transliterate",
    "يبيتران_سيمبل_سيمبل_يبيتران_ترانسليتيرات": "epitran.simple.SimpleEpitran.transliterate",
    "يبيتران_سيمبل_سيمبل_يبيتران_جلب_تونيس": "epitran.simple.SimpleEpitran.get_tones",
    "يبيتران_سيمبل_سيمبل_يبيتران_جينيرال_اعكس_ترانس": "epitran.simple.SimpleEpitran.general_reverse_trans",
    "يبيتران_سيمبل_سيمبل_يبيتران_جينيرال_ترانس": "epitran.simple.SimpleEpitran.general_trans",
    "يبيتران_سيمبل_سيمبل_يبيتران_صارم_ترانس": "epitran.simple.SimpleEpitran.strict_trans",
    "يبيتران_سيمبل_سيمبل_يبيتران_كلمة_إلى_توبليس": "epitran.simple.SimpleEpitran.word_to_tuples",
    "يبيتران_سيمبل_سيمبل_يبيتران_هل_كورين": "epitran.simple.SimpleEpitran.is_korean",
    "يبيتران_سيمبل_سيمبل_يبيتران_يبا_سيجس": "epitran.simple.SimpleEpitran.ipa_segs",
    "يبيتران_سيمبل_سيمبل_يبيتران_يحتوي_كورين_سيلابليس": "epitran.simple.SimpleEpitran.contains_korean_syllables",
    "يبيتران_فليت_فليت": "epitran.flite.Flite",
    "يبيتران_فليت_فليت_T_2_P": "epitran.flite.FliteT2P",
    "يبيتران_فليت_فليت_T_2_P_ينجليش_ج_2_ب": "epitran.flite.FliteT2P.english_g2p",
    "يبيتران_فليت_فليت_اربا_إلى_يبا": "epitran.flite.Flite.arpa_to_ipa",
    "يبيتران_فليت_فليت_اربا_نص_إلى_قائمة": "epitran.flite.Flite.arpa_text_to_list",
    "يبيتران_فليت_فليت_ترانسليتيرات": "epitran.flite.Flite.transliterate",
    "يبيتران_فليت_فليت_صارم_ترانس": "epitran.flite.Flite.strict_trans",
    "يبيتران_فليت_فليت_كلمة_إلى_توبليس": "epitran.flite.Flite.word_to_tuples",
    "يبيتران_فليت_فليت_ليكس_لوكوب": "epitran.flite.FliteLexLookup",
    "يبيتران_فليت_فليت_ليكس_لوكوب_اربا_نص_إلى_قائمة": "epitran.flite.FliteLexLookup.arpa_text_to_list",
    "يبيتران_فليت_فليت_ليكس_لوكوب_ينجليش_ج_2_ب": "epitran.flite.FliteLexLookup.english_g2p",
    "يبيتران_فليت_فليت_نورماليز": "epitran.flite.Flite.normalize",
    "يبيتران_فليت_فليت_ينجليش_ج_2_ب": "epitran.flite.Flite.english_g2p",
    "يبيتران_فيكتور_فيكتورس_ويث_IPA_سباك": "epitran.vector.VectorsWithIPASpace",
    "يبيتران_فيكتور_فيكتورس_ويث_IPA_سباك_كلمة_إلى_سيجس": "epitran.vector.VectorsWithIPASpace.word_to_segs",
    "يبيتران_كسامبا_X_سامبا": "epitran.xsampa.XSampa",
    "يبيتران_كسامبا_X_سامبا_الأطول_بريفيكس": "epitran.xsampa.XSampa.longest_prefix",
    "يبيتران_كسامبا_X_سامبا_بريفيكسيس": "epitran.xsampa.XSampa.prefixes",
    "يبيتران_كسامبا_X_سامبا_يبا_2_كس": "epitran.xsampa.XSampa.ipa2xs",
    "يبيتران_ليجاتوريز_كونفيرت_افريكاتيس_إلى_ليجاتوريس": "epitran.ligaturize.convert_affricates_to_ligatures",
    "يبيتران_ميتا_جلب_افتراضي_نمط": "epitran.meta.get_default_mode",
    "يبيتران_ميتا_سوبورتيد_لانج": "epitran.meta.supported_lang",
    "يبيتران_يبيهان_ميسينج_بيانات": "epitran.epihan.MissingData",
    "يبيتران_يبيهان_يبي_جبان": "epitran.epihan.EpiJpan",
    "يبيتران_يبيهان_يبي_جبان_ترانسليتيرات": "epitran.epihan.EpiJpan.transliterate",
    "يبيتران_يبيهان_يبي_جبان_نورماليز_بونك": "epitran.epihan.EpiJpan.normalize_punc",
    "يبيتران_يبيهان_يبي_كانتو": "epitran.epihan.EpiCanto",
    "يبيتران_يبيهان_يبيهان": "epitran.epihan.Epihan",
    "يبيتران_يبيهان_يبيهان_تراديتيونال": "epitran.epihan.EpihanTraditional",
    "يبيتران_يبيهان_يبيهان_ترانسليتيرات": "epitran.epihan.Epihan.transliterate",
    "يبيتران_يبيهان_يبيهان_صارم_ترانس": "epitran.epihan.Epihan.strict_trans",
    "يبيتران_يبيهان_يبيهان_نورماليز_بونك": "epitran.epihan.Epihan.normalize_punc",
    "يبيتران_يكسيبتيونس_داتافيل_خطأ": "epitran.exceptions.DatafileError",
    "يبيتران_يكسيبتيونس_فيتور_قيمة_خطأ": "epitran.exceptions.FeatureValueError",
    "يبيتران_يكسيبتيونس_مابينج_خطأ": "epitran.exceptions.MappingError",
}

EPITRAN_CONSTS = {
    "يبيتران_دونلود_CC_CANTO_URL": "epitran.download.CC_CANTO_URL",
    "يبيتران_دونلود_سيديكت_URL": "epitran.download.CEDICT_URL",
    "يبيتران_دونلود_وبينديكت_JA_URL": "epitran.download.OPENDICT_JA_URL",
    "يبيتران_سيديكت_ASCII_CHARS": "epitran.cedict.ASCII_CHARS",
    "يبيتران_سيمبل_TYPE_تشيكينج": "epitran.simple.TYPE_CHECKING",
}

IMPORT_MODULES = ['epitran', 'epitran.backoff', 'epitran.cedict', 'epitran.dictfirst', 'epitran.download', 'epitran.epihan', 'epitran.exceptions', 'epitran.flite', 'epitran.ligaturize', 'epitran.meta', 'epitran.ppprocessor', 'epitran.puncnorm', 'epitran.reromanize', 'epitran.rules', 'epitran.simple', 'epitran.space', 'epitran.stripdiacritics', 'epitran.tir2pp', 'epitran.vector', 'epitran.xsampa']
IMPORT_CHECK = r"(?<![\w.])(?:epitran)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPITRAN_HELP = [
    "# epitran - مكتبة epitran للغة APL",
]

_EPITRAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _epitran_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPITRAN_CONSTS:
        return EPITRAN_CONSTS[word]
    if word in EPITRAN_FUNCS:
        return EPITRAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPITRAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPITRAN_TOKEN.sub(_epitran_replace, text)
