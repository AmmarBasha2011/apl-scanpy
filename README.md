Last updated: 2026-12-04

# مكتبة scanpy للغة APL

مكتبة scanpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `scanpy`.

## التثبيت

```
عمار مكتبة تحميل scanpy
```

أو من داخل مشروعك:

```apl
استورد scanpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `scanpy`، فلازم تكون متسطبة:

```
pip install scanpy
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 47، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سكانبي_تسجيل_برينت_فيرسيون_اند_تاريخ` | `scanpy.logging.print_version_and_date` | دالة |
| `سكانبي_تسجيل_برينت_فيرسيونس` | `scanpy.logging.print_versions` | دالة |
| `سكانبي_تسجيل_برينت_هيدير` | `scanpy.logging.print_header` | دالة |
| `سكانبي_تسجيل_خطأ` | `scanpy.logging.error` | دالة |
| `سكانبي_تسجيل_ديبوج` | `scanpy.logging.debug` | دالة |
| `سكانبي_تسجيل_معلومات` | `scanpy.logging.info` | دالة |
| `سكانبي_تسجيل_هينت` | `scanpy.logging.hint` | دالة |
| `سكانبي_تسجيل_وارنينج` | `scanpy.logging.warning` | دالة |
| `سكانبي_جلب_جلب_رانك_جينيس_جراوبس_دف` | `scanpy.get.get.rank_genes_groups_df` | دالة |
| `سكانبي_جلب_جلب_فار_دف` | `scanpy.get.get.var_df` | دالة |
| `سكانبي_جلب_جلب_وبس_دف` | `scanpy.get.get.obs_df` | دالة |
| `سكانبي_ريدوريت_اقرأ` | `scanpy.readwrite.read` | دالة |
| `سكانبي_ريدوريت_اقرأ_10_كس_متكس` | `scanpy.readwrite.read_10x_mtx` | دالة |
| `سكانبي_ريدوريت_اقرأ_10_كس_ه_5` | `scanpy.readwrite.read_10x_h5` | دالة |
| `سكانبي_ريدوريت_اقرأ_بارامس` | `scanpy.readwrite.read_params` | دالة |
| `سكانبي_ريدوريت_اقرأ_فيسيوم` | `scanpy.readwrite.read_visium` | دالة |
| `سكانبي_ريدوريت_اكتب` | `scanpy.readwrite.write` | دالة |
| `سكانبي_ريدوريت_اكتب_بارامس` | `scanpy.readwrite.write_params` | دالة |
| `سكانبي_ريدوريت_جلب_وسيد_فيليس` | `scanpy.readwrite.get_used_files` | دالة |
| `سكانبي_ريدوريت_كونفيرت_منطقي` | `scanpy.readwrite.convert_bool` | دالة |
| `سكانبي_ريدوريت_كونفيرت_نص` | `scanpy.readwrite.convert_string` | دالة |
| `سكانبي_ريدوريت_هل_صحيح` | `scanpy.readwrite.is_int` | دالة |
| `سكانبي_ريدوريت_هل_عشري` | `scanpy.readwrite.is_float` | دالة |
| `سكانبي_ريدوريت_هل_فاليد_فيلينام` | `scanpy.readwrite.is_valid_filename` | دالة |
| `سكانبي_كلي_كونسول_مين` | `scanpy.cli.console_main` | دالة |
| `سكانبي_كلي_مين` | `scanpy.cli.main` | دالة |
| `سكانبي_نيغبورس_عند_فلي_سيم_ماتريكس` | `scanpy.neighbors.OnFlySymMatrix` | دالة |
| `سكانبي_نيغبورس_عند_فلي_سيم_ماتريكس_ريستريكت` | `scanpy.neighbors.OnFlySymMatrix.restrict` | دالة |
| `سكانبي_نيغبورس_فلات_تري` | `scanpy.neighbors.FlatTree` | دالة |
| `سكانبي_نيغبورس_كودس_فور_ترانسفورمير` | `scanpy.neighbors.KwdsForTransformer` | دالة |
| `سكانبي_نيغبورس_نيغبورس` | `scanpy.neighbors.Neighbors` | دالة |
| `سكانبي_نيغبورس_نيغبورس_2` | `scanpy.neighbors.neighbors` | دالة |
| `سكانبي_نيغبورس_نيغبورس_إلى_يجراف` | `scanpy.neighbors.Neighbors.to_igraph` | دالة |
| `سكانبي_نيغبورس_نيغبورس_بارامس` | `scanpy.neighbors.NeighborsParams` | دالة |
| `سكانبي_نيغبورس_نيغبورس_كومبوت_ترانسيتيونس` | `scanpy.neighbors.Neighbors.compute_transitions` | دالة |
| `سكانبي_نيغبورس_نيغبورس_كومبوت_نيغبورس` | `scanpy.neighbors.Neighbors.compute_neighbors` | دالة |
| `سكانبي_نيغبورس_نيغبورس_كومبوت_يجين` | `scanpy.neighbors.Neighbors.compute_eigen` | دالة |
| `سكانبي_يكستيرنال_بل_تريماب` | `scanpy.external.pl.trimap` | دالة |
| `سكانبي_يكستيرنال_بل_سام` | `scanpy.external.pl.sam` | دالة |
| `سكانبي_يكستيرنال_بل_فات` | `scanpy.external.pl.phate` | دالة |
| `سكانبي_يكستيرنال_بل_هارموني_تيميسيريس` | `scanpy.external.pl.harmony_timeseries` | دالة |
| `سكانبي_يكستيرنال_بل_ويشبون_ماركير_تراجيكتوري` | `scanpy.external.pl.wishbone_marker_trajectory` | دالة |
| `سكانبي_يكستيرنال_يكسبورتينج_اكتب_سبارس_نبز` | `scanpy.external.exporting.write_sparse_npz` | دالة |
| `سكانبي_يكستيرنال_يكسبورتينج_اكتب_هدف_5_جينيس` | `scanpy.external.exporting.write_hdf5_genes` | دالة |
| `سكانبي_يكستيرنال_يكسبورتينج_اكتب_هدف_5_سيلس` | `scanpy.external.exporting.write_hdf5_cells` | دالة |
| `سكانبي_يكستيرنال_يكسبورتينج_سبرينج_بروجيكت` | `scanpy.external.exporting.spring_project` | دالة |
| `سكانبي_يكستيرنال_يكسبورتينج_سيلبروسير` | `scanpy.external.exporting.cellbrowser` | دالة |
| `سكانبي_TYPE_تشيكينج` | `scanpy.TYPE_CHECKING` | ثابت |
| `سكانبي_بلوتينج_باليتيس_TYPE_تشيكينج` | `scanpy.plotting.palettes.TYPE_CHECKING` | ثابت |
| `سكانبي_تسجيل_DEBUG` | `scanpy.logging.DEBUG` | ثابت |
| `سكانبي_تسجيل_ERROR` | `scanpy.logging.ERROR` | ثابت |
| `سكانبي_تسجيل_HINT` | `scanpy.logging.HINT` | ثابت |
| `سكانبي_تسجيل_INFO` | `scanpy.logging.INFO` | ثابت |
| `سكانبي_تسجيل_TYPE_تشيكينج` | `scanpy.logging.TYPE_CHECKING` | ثابت |
| `سكانبي_تسجيل_كريتيكال` | `scanpy.logging.CRITICAL` | ثابت |
| `سكانبي_تسجيل_وارنينج_2` | `scanpy.logging.WARNING` | ثابت |
| `سكانبي_تولس_TYPE_تشيكينج` | `scanpy.tools.TYPE_CHECKING` | ثابت |
| `سكانبي_جلب_جلب_TYPE_تشيكينج` | `scanpy.get.get.TYPE_CHECKING` | ثابت |
| `سكانبي_ريدوريت_TYPE_تشيكينج` | `scanpy.readwrite.TYPE_CHECKING` | ثابت |
| `سكانبي_كلي_TYPE_تشيكينج` | `scanpy.cli.TYPE_CHECKING` | ثابت |
| `سكانبي_نيغبورس_N_DCS` | `scanpy.neighbors.N_DCS` | ثابت |
| `سكانبي_نيغبورس_N_PCS` | `scanpy.neighbors.N_PCS` | ثابت |
| `سكانبي_نيغبورس_TYPE_تشيكينج` | `scanpy.neighbors.TYPE_CHECKING` | ثابت |
| `سكانبي_يكستيرنال_بل_TYPE_تشيكينج` | `scanpy.external.pl.TYPE_CHECKING` | ثابت |
| `سكانبي_يكستيرنال_يكسبورتينج_TYPE_تشيكينج` | `scanpy.external.exporting.TYPE_CHECKING` | ثابت |
