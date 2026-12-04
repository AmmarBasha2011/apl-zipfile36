# مكتبة zipfile36 للغة APL

مكتبة zipfile36 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `zipfile36`.

## التثبيت

```
عمار مكتبة تحميل zipfile36
```

أو من داخل مشروعك:

```apl
استورد zipfile36
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `zipfile36`، فلازم تكون متسطبة:

```
pip install zipfile36
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 36، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `زيبفيل_36_LZMA_ديكومبريسور` | `zipfile36.LZMADecompressor` | دالة |
| `زيبفيل_36_LZMA_ديكومبريسور_ديكومبريس` | `zipfile36.LZMADecompressor.decompress` | دالة |
| `زيبفيل_36_LZMA_كومبريسور` | `zipfile36.LZMACompressor` | دالة |
| `زيبفيل_36_LZMA_كومبريسور_فلوش` | `zipfile36.LZMACompressor.flush` | دالة |
| `زيبفيل_36_LZMA_كومبريسور_كومبريس` | `zipfile36.LZMACompressor.compress` | دالة |
| `زيبفيل_36_اضمم_معلومات` | `zipfile36.ZipInfo` | دالة |
| `زيبفيل_36_اضمم_معلومات_فروم_ملف` | `zipfile36.ZipInfo.from_file` | دالة |
| `زيبفيل_36_اضمم_معلومات_ملف_هيدير` | `zipfile36.ZipInfo.FileHeader` | دالة |
| `زيبفيل_36_اضمم_معلومات_هل_دير` | `zipfile36.ZipInfo.is_dir` | دالة |
| `زيبفيل_36_اضمم_ملف` | `zipfile36.ZipFile` | دالة |
| `زيبفيل_36_اضمم_ملف_أغلق` | `zipfile36.ZipFile.close` | دالة |
| `زيبفيل_36_اضمم_ملف_افتح` | `zipfile36.ZipFile.open` | دالة |
| `زيبفيل_36_اضمم_ملف_اقرأ` | `zipfile36.ZipFile.read` | دالة |
| `زيبفيل_36_اضمم_ملف_اكتب` | `zipfile36.ZipFile.write` | دالة |
| `زيبفيل_36_اضمم_ملف_برينتدير` | `zipfile36.ZipFile.printdir` | دالة |
| `زيبفيل_36_اضمم_ملف_تيستزيب` | `zipfile36.ZipFile.testzip` | دالة |
| `زيبفيل_36_اضمم_ملف_جيتينفو` | `zipfile36.ZipFile.getinfo` | دالة |
| `زيبفيل_36_اضمم_ملف_سيتباسورد` | `zipfile36.ZipFile.setpassword` | دالة |
| `زيبفيل_36_اضمم_ملف_ناميليست` | `zipfile36.ZipFile.namelist` | دالة |
| `زيبفيل_36_اضمم_ملف_وريتيستر` | `zipfile36.ZipFile.writestr` | دالة |
| `زيبفيل_36_اضمم_ملف_يكستراكت` | `zipfile36.ZipFile.extract` | دالة |
| `زيبفيل_36_اضمم_ملف_يكستراكتال` | `zipfile36.ZipFile.extractall` | دالة |
| `زيبفيل_36_اضمم_ملف_ينفوليست` | `zipfile36.ZipFile.infolist` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف` | `zipfile36.ZipExtFile` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_أغلق` | `zipfile36.ZipExtFile.close` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_اطّلع` | `zipfile36.ZipExtFile.peek` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_اقرأ` | `zipfile36.ZipExtFile.read` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_اقرأ_1` | `zipfile36.ZipExtFile.read1` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_ريدابل` | `zipfile36.ZipExtFile.readable` | دالة |
| `زيبفيل_36_اضمم_يكست_ملف_ريدلين` | `zipfile36.ZipExtFile.readline` | دالة |
| `زيبفيل_36_باد_اضمم_ملف` | `zipfile36.BadZipFile` | دالة |
| `زيبفيل_36_بي_اضمم_ملف` | `zipfile36.PyZipFile` | دالة |
| `زيبفيل_36_بي_اضمم_ملف_وريتيبي` | `zipfile36.PyZipFile.writepy` | دالة |
| `زيبفيل_36_لارج_اضمم_ملف` | `zipfile36.LargeZipFile` | دالة |
| `زيبفيل_36_مين` | `zipfile36.main` | دالة |
| `زيبفيل_36_هل_زيبفيل` | `zipfile36.is_zipfile` | دالة |
| `زيبفيل_36_BZIP2_فيرسيون` | `zipfile36.BZIP2_VERSION` | ثابت |
| `زيبفيل_36_LZMA_فيرسيون` | `zipfile36.LZMA_VERSION` | ثابت |
| `زيبفيل_36_MAX_يكستراكت_فيرسيون` | `zipfile36.MAX_EXTRACT_VERSION` | ثابت |
| `زيبفيل_36_ZIP64_LIMIT` | `zipfile36.ZIP64_LIMIT` | ثابت |
| `زيبفيل_36_ZIP64_فيرسيون` | `zipfile36.ZIP64_VERSION` | ثابت |
| `زيبفيل_36_ZIP_BZIP2` | `zipfile36.ZIP_BZIP2` | ثابت |
| `زيبفيل_36_ZIP_LZMA` | `zipfile36.ZIP_LZMA` | ثابت |
| `زيبفيل_36_ZIP_MAX_كومينت` | `zipfile36.ZIP_MAX_COMMENT` | ثابت |
| `زيبفيل_36_ZIP_ديفلاتيد` | `zipfile36.ZIP_DEFLATED` | ثابت |
| `زيبفيل_36_ZIP_ستوريد` | `zipfile36.ZIP_STORED` | ثابت |
| `زيبفيل_36_ZIP_فيليكاونت_LIMIT` | `zipfile36.ZIP_FILECOUNT_LIMIT` | ثابت |
| `زيبفيل_36_اضمم_يكست_ملف_MAX_N` | `zipfile36.ZipExtFile.MAX_N` | ثابت |
| `زيبفيل_36_اضمم_يكست_ملف_MIN_READ_SIZE` | `zipfile36.ZipExtFile.MIN_READ_SIZE` | ثابت |
| `زيبفيل_36_افتراضي_فيرسيون` | `zipfile36.DEFAULT_VERSION` | ثابت |
