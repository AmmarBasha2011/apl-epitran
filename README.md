# مكتبة epitran للغة APL

مكتبة epitran للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `epitran`.

## التثبيت

```
عمار مكتبة تحميل epitran
```

أو من داخل مشروعك:

```apl
استورد epitran
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `epitran`، فلازم تكون متسطبة:

```
pip install epitran
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 84، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يبيتران_باكوف_باكوف` | `epitran.backoff.Backoff` | دالة |
| `يبيتران_باكوف_باكوف_ترانس_قائمة` | `epitran.backoff.Backoff.trans_list` | دالة |
| `يبيتران_باكوف_باكوف_ترانسليتيرات` | `epitran.backoff.Backoff.transliterate` | دالة |
| `يبيتران_باكوف_باكوف_كسامبا_قائمة` | `epitran.backoff.Backoff.xsampa_list` | دالة |
| `يبيتران_بروسيسور_بر_بوست_بروسيسور` | `epitran.ppprocessor.PrePostProcessor` | دالة |
| `يبيتران_بروسيسور_بر_بوست_بروسيسور_بروسيس` | `epitran.ppprocessor.PrePostProcessor.process` | دالة |
| `يبيتران_بونكنورم_بونك_نورم` | `epitran.puncnorm.PuncNorm` | دالة |
| `يبيتران_بونكنورم_بونك_نورم_نورم` | `epitran.puncnorm.PuncNorm.norm` | دالة |
| `يبيتران_تير_2_ب_تير_2_PP` | `epitran.tir2pp.Tir2PP` | دالة |
| `يبيتران_تير_2_ب_تير_2_PP_ابلي` | `epitran.tir2pp.Tir2PP.apply` | دالة |
| `يبيتران_دونلود_أساس_دير` | `epitran.download.base_dir` | دالة |
| `يبيتران_دونلود_سيديكت` | `epitran.download.cedict` | دالة |
| `يبيتران_دونلود_ك_كانتو` | `epitran.download.cc_canto` | دالة |
| `يبيتران_دونلود_وبينديكت_جا` | `epitran.download.opendict_ja` | دالة |
| `يبيتران_ديكتفيرست_قاموس_أول` | `epitran.dictfirst.DictFirst` | دالة |
| `يبيتران_ديكتفيرست_قاموس_أول_ترانسليتيرات` | `epitran.dictfirst.DictFirst.transliterate` | دالة |
| `يبيتران_روليس_رول_ملف_خطأ` | `epitran.rules.RuleFileError` | دالة |
| `يبيتران_روليس_روليس` | `epitran.rules.Rules` | دالة |
| `يبيتران_روليس_روليس_ابلي` | `epitran.rules.Rules.apply` | دالة |
| `يبيتران_روليس_لاشيء_2_نص` | `epitran.rules.none2str` | دالة |
| `يبيتران_ريرومانيز_ري_رومانيزير` | `epitran.reromanize.ReRomanizer` | دالة |
| `يبيتران_ريرومانيز_ري_رومانيزير_ريرومانيز` | `epitran.reromanize.ReRomanizer.reromanize` | دالة |
| `يبيتران_ريرومانيز_ري_رومانيزير_ريرومانيز_يبا` | `epitran.reromanize.ReRomanizer.reromanize_ipa` | دالة |
| `يبيتران_سباك_سباك` | `epitran.space.Space` | دالة |
| `يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس` | `epitran.stripdiacritics.StripDiacritics` | دالة |
| `يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس_بروسيس` | `epitran.stripdiacritics.StripDiacritics.process` | دالة |
| `يبيتران_ستريبدياكريتيكس_ستريب_دياكريتيكس_ستريب_سبيسيفيد_دياكريتيكس` | `epitran.stripdiacritics.StripDiacritics.strip_specified_diacritics` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري` | `epitran.cedict.CEDictTrie` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_الأطول_بريفيكس` | `epitran.cedict.CEDictTrie.longest_prefix` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_بريفيكسيس` | `epitran.cedict.CEDictTrie.prefixes` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_توكينيز` | `epitran.cedict.CEDictTrie.tokenize` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس` | `epitran.cedict.CEDictTrieForJapanese` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_الأطول_بريفيكس` | `epitran.cedict.CEDictTrieForJapanese.longest_prefix` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_بريفيكسيس` | `epitran.cedict.CEDictTrieForJapanese.prefixes` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_توكينيز` | `epitran.cedict.CEDictTrieForJapanese.tokenize` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_جابانيس_يملك_مفتاح` | `epitran.cedict.CEDictTrieForJapanese.has_key` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_فور_كانتونيس` | `epitran.cedict.CEDictTrieForCantonese` | دالة |
| `يبيتران_سيديكت_CE_قاموس_تري_يملك_مفتاح` | `epitran.cedict.CEDictTrie.has_key` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران` | `epitran.simple.SimpleEpitran` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_اعكس_ترانسليتيرات` | `epitran.simple.SimpleEpitran.reverse_transliterate` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_ترانسليتيرات` | `epitran.simple.SimpleEpitran.transliterate` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_جلب_تونيس` | `epitran.simple.SimpleEpitran.get_tones` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_جينيرال_اعكس_ترانس` | `epitran.simple.SimpleEpitran.general_reverse_trans` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_جينيرال_ترانس` | `epitran.simple.SimpleEpitran.general_trans` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_صارم_ترانس` | `epitran.simple.SimpleEpitran.strict_trans` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_كلمة_إلى_توبليس` | `epitran.simple.SimpleEpitran.word_to_tuples` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_هل_كورين` | `epitran.simple.SimpleEpitran.is_korean` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_يبا_سيجس` | `epitran.simple.SimpleEpitran.ipa_segs` | دالة |
| `يبيتران_سيمبل_سيمبل_يبيتران_يحتوي_كورين_سيلابليس` | `epitran.simple.SimpleEpitran.contains_korean_syllables` | دالة |
| `يبيتران_فليت_فليت` | `epitran.flite.Flite` | دالة |
| `يبيتران_فليت_فليت_T_2_P` | `epitran.flite.FliteT2P` | دالة |
| `يبيتران_فليت_فليت_T_2_P_ينجليش_ج_2_ب` | `epitran.flite.FliteT2P.english_g2p` | دالة |
| `يبيتران_فليت_فليت_اربا_إلى_يبا` | `epitran.flite.Flite.arpa_to_ipa` | دالة |
| `يبيتران_فليت_فليت_اربا_نص_إلى_قائمة` | `epitran.flite.Flite.arpa_text_to_list` | دالة |
| `يبيتران_فليت_فليت_ترانسليتيرات` | `epitran.flite.Flite.transliterate` | دالة |
| `يبيتران_فليت_فليت_صارم_ترانس` | `epitran.flite.Flite.strict_trans` | دالة |
| `يبيتران_فليت_فليت_كلمة_إلى_توبليس` | `epitran.flite.Flite.word_to_tuples` | دالة |
| `يبيتران_فليت_فليت_ليكس_لوكوب` | `epitran.flite.FliteLexLookup` | دالة |
| `يبيتران_فليت_فليت_ليكس_لوكوب_اربا_نص_إلى_قائمة` | `epitran.flite.FliteLexLookup.arpa_text_to_list` | دالة |
| `يبيتران_فليت_فليت_ليكس_لوكوب_ينجليش_ج_2_ب` | `epitran.flite.FliteLexLookup.english_g2p` | دالة |
| `يبيتران_فليت_فليت_نورماليز` | `epitran.flite.Flite.normalize` | دالة |
| `يبيتران_فليت_فليت_ينجليش_ج_2_ب` | `epitran.flite.Flite.english_g2p` | دالة |
| `يبيتران_فيكتور_فيكتورس_ويث_IPA_سباك` | `epitran.vector.VectorsWithIPASpace` | دالة |
| `يبيتران_فيكتور_فيكتورس_ويث_IPA_سباك_كلمة_إلى_سيجس` | `epitran.vector.VectorsWithIPASpace.word_to_segs` | دالة |
| `يبيتران_كسامبا_X_سامبا` | `epitran.xsampa.XSampa` | دالة |
| `يبيتران_كسامبا_X_سامبا_الأطول_بريفيكس` | `epitran.xsampa.XSampa.longest_prefix` | دالة |
| `يبيتران_كسامبا_X_سامبا_بريفيكسيس` | `epitran.xsampa.XSampa.prefixes` | دالة |
| `يبيتران_كسامبا_X_سامبا_يبا_2_كس` | `epitran.xsampa.XSampa.ipa2xs` | دالة |
| `يبيتران_ليجاتوريز_كونفيرت_افريكاتيس_إلى_ليجاتوريس` | `epitran.ligaturize.convert_affricates_to_ligatures` | دالة |
| `يبيتران_ميتا_جلب_افتراضي_نمط` | `epitran.meta.get_default_mode` | دالة |
| `يبيتران_ميتا_سوبورتيد_لانج` | `epitran.meta.supported_lang` | دالة |
| `يبيتران_يبيهان_ميسينج_بيانات` | `epitran.epihan.MissingData` | دالة |
| `يبيتران_يبيهان_يبي_جبان` | `epitran.epihan.EpiJpan` | دالة |
| `يبيتران_يبيهان_يبي_جبان_ترانسليتيرات` | `epitran.epihan.EpiJpan.transliterate` | دالة |
| `يبيتران_يبيهان_يبي_جبان_نورماليز_بونك` | `epitran.epihan.EpiJpan.normalize_punc` | دالة |
| `يبيتران_يبيهان_يبي_كانتو` | `epitran.epihan.EpiCanto` | دالة |
| `يبيتران_يبيهان_يبيهان` | `epitran.epihan.Epihan` | دالة |
| `يبيتران_يبيهان_يبيهان_تراديتيونال` | `epitran.epihan.EpihanTraditional` | دالة |
| `يبيتران_يبيهان_يبيهان_ترانسليتيرات` | `epitran.epihan.Epihan.transliterate` | دالة |
| `يبيتران_يبيهان_يبيهان_صارم_ترانس` | `epitran.epihan.Epihan.strict_trans` | دالة |
| `يبيتران_يبيهان_يبيهان_نورماليز_بونك` | `epitran.epihan.Epihan.normalize_punc` | دالة |
| `يبيتران_يكسيبتيونس_داتافيل_خطأ` | `epitran.exceptions.DatafileError` | دالة |
| `يبيتران_يكسيبتيونس_فيتور_قيمة_خطأ` | `epitran.exceptions.FeatureValueError` | دالة |
| `يبيتران_يكسيبتيونس_مابينج_خطأ` | `epitran.exceptions.MappingError` | دالة |
| `يبيتران_دونلود_CC_CANTO_URL` | `epitran.download.CC_CANTO_URL` | ثابت |
| `يبيتران_دونلود_سيديكت_URL` | `epitran.download.CEDICT_URL` | ثابت |
| `يبيتران_دونلود_وبينديكت_JA_URL` | `epitran.download.OPENDICT_JA_URL` | ثابت |
| `يبيتران_سيديكت_ASCII_CHARS` | `epitran.cedict.ASCII_CHARS` | ثابت |
| `يبيتران_سيمبل_TYPE_تشيكينج` | `epitran.simple.TYPE_CHECKING` | ثابت |
