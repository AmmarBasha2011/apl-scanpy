"""مولّد تلقائياً — مكتبة scanpy لـ APL.

مكتبة scanpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scanpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCANPY_FUNCS = {
    "سكانبي_تسجيل_برينت_فيرسيون_اند_تاريخ": "scanpy.logging.print_version_and_date",
    "سكانبي_تسجيل_برينت_فيرسيونس": "scanpy.logging.print_versions",
    "سكانبي_تسجيل_برينت_هيدير": "scanpy.logging.print_header",
    "سكانبي_تسجيل_خطأ": "scanpy.logging.error",
    "سكانبي_تسجيل_ديبوج": "scanpy.logging.debug",
    "سكانبي_تسجيل_معلومات": "scanpy.logging.info",
    "سكانبي_تسجيل_هينت": "scanpy.logging.hint",
    "سكانبي_تسجيل_وارنينج": "scanpy.logging.warning",
    "سكانبي_جلب_جلب_رانك_جينيس_جراوبس_دف": "scanpy.get.get.rank_genes_groups_df",
    "سكانبي_جلب_جلب_فار_دف": "scanpy.get.get.var_df",
    "سكانبي_جلب_جلب_وبس_دف": "scanpy.get.get.obs_df",
    "سكانبي_ريدوريت_اقرأ": "scanpy.readwrite.read",
    "سكانبي_ريدوريت_اقرأ_10_كس_متكس": "scanpy.readwrite.read_10x_mtx",
    "سكانبي_ريدوريت_اقرأ_10_كس_ه_5": "scanpy.readwrite.read_10x_h5",
    "سكانبي_ريدوريت_اقرأ_بارامس": "scanpy.readwrite.read_params",
    "سكانبي_ريدوريت_اقرأ_فيسيوم": "scanpy.readwrite.read_visium",
    "سكانبي_ريدوريت_اكتب": "scanpy.readwrite.write",
    "سكانبي_ريدوريت_اكتب_بارامس": "scanpy.readwrite.write_params",
    "سكانبي_ريدوريت_جلب_وسيد_فيليس": "scanpy.readwrite.get_used_files",
    "سكانبي_ريدوريت_كونفيرت_منطقي": "scanpy.readwrite.convert_bool",
    "سكانبي_ريدوريت_كونفيرت_نص": "scanpy.readwrite.convert_string",
    "سكانبي_ريدوريت_هل_صحيح": "scanpy.readwrite.is_int",
    "سكانبي_ريدوريت_هل_عشري": "scanpy.readwrite.is_float",
    "سكانبي_ريدوريت_هل_فاليد_فيلينام": "scanpy.readwrite.is_valid_filename",
    "سكانبي_كلي_كونسول_مين": "scanpy.cli.console_main",
    "سكانبي_كلي_مين": "scanpy.cli.main",
    "سكانبي_نيغبورس_عند_فلي_سيم_ماتريكس": "scanpy.neighbors.OnFlySymMatrix",
    "سكانبي_نيغبورس_عند_فلي_سيم_ماتريكس_ريستريكت": "scanpy.neighbors.OnFlySymMatrix.restrict",
    "سكانبي_نيغبورس_فلات_تري": "scanpy.neighbors.FlatTree",
    "سكانبي_نيغبورس_كودس_فور_ترانسفورمير": "scanpy.neighbors.KwdsForTransformer",
    "سكانبي_نيغبورس_نيغبورس": "scanpy.neighbors.Neighbors",
    "سكانبي_نيغبورس_نيغبورس_2": "scanpy.neighbors.neighbors",
    "سكانبي_نيغبورس_نيغبورس_إلى_يجراف": "scanpy.neighbors.Neighbors.to_igraph",
    "سكانبي_نيغبورس_نيغبورس_بارامس": "scanpy.neighbors.NeighborsParams",
    "سكانبي_نيغبورس_نيغبورس_كومبوت_ترانسيتيونس": "scanpy.neighbors.Neighbors.compute_transitions",
    "سكانبي_نيغبورس_نيغبورس_كومبوت_نيغبورس": "scanpy.neighbors.Neighbors.compute_neighbors",
    "سكانبي_نيغبورس_نيغبورس_كومبوت_يجين": "scanpy.neighbors.Neighbors.compute_eigen",
    "سكانبي_يكستيرنال_بل_تريماب": "scanpy.external.pl.trimap",
    "سكانبي_يكستيرنال_بل_سام": "scanpy.external.pl.sam",
    "سكانبي_يكستيرنال_بل_فات": "scanpy.external.pl.phate",
    "سكانبي_يكستيرنال_بل_هارموني_تيميسيريس": "scanpy.external.pl.harmony_timeseries",
    "سكانبي_يكستيرنال_بل_ويشبون_ماركير_تراجيكتوري": "scanpy.external.pl.wishbone_marker_trajectory",
    "سكانبي_يكستيرنال_يكسبورتينج_اكتب_سبارس_نبز": "scanpy.external.exporting.write_sparse_npz",
    "سكانبي_يكستيرنال_يكسبورتينج_اكتب_هدف_5_جينيس": "scanpy.external.exporting.write_hdf5_genes",
    "سكانبي_يكستيرنال_يكسبورتينج_اكتب_هدف_5_سيلس": "scanpy.external.exporting.write_hdf5_cells",
    "سكانبي_يكستيرنال_يكسبورتينج_سبرينج_بروجيكت": "scanpy.external.exporting.spring_project",
    "سكانبي_يكستيرنال_يكسبورتينج_سيلبروسير": "scanpy.external.exporting.cellbrowser",
}

SCANPY_CONSTS = {
    "سكانبي_TYPE_تشيكينج": "scanpy.TYPE_CHECKING",
    "سكانبي_بلوتينج_باليتيس_TYPE_تشيكينج": "scanpy.plotting.palettes.TYPE_CHECKING",
    "سكانبي_تسجيل_DEBUG": "scanpy.logging.DEBUG",
    "سكانبي_تسجيل_ERROR": "scanpy.logging.ERROR",
    "سكانبي_تسجيل_HINT": "scanpy.logging.HINT",
    "سكانبي_تسجيل_INFO": "scanpy.logging.INFO",
    "سكانبي_تسجيل_TYPE_تشيكينج": "scanpy.logging.TYPE_CHECKING",
    "سكانبي_تسجيل_كريتيكال": "scanpy.logging.CRITICAL",
    "سكانبي_تسجيل_وارنينج_2": "scanpy.logging.WARNING",
    "سكانبي_تولس_TYPE_تشيكينج": "scanpy.tools.TYPE_CHECKING",
    "سكانبي_جلب_جلب_TYPE_تشيكينج": "scanpy.get.get.TYPE_CHECKING",
    "سكانبي_ريدوريت_TYPE_تشيكينج": "scanpy.readwrite.TYPE_CHECKING",
    "سكانبي_كلي_TYPE_تشيكينج": "scanpy.cli.TYPE_CHECKING",
    "سكانبي_نيغبورس_N_DCS": "scanpy.neighbors.N_DCS",
    "سكانبي_نيغبورس_N_PCS": "scanpy.neighbors.N_PCS",
    "سكانبي_نيغبورس_TYPE_تشيكينج": "scanpy.neighbors.TYPE_CHECKING",
    "سكانبي_يكستيرنال_بل_TYPE_تشيكينج": "scanpy.external.pl.TYPE_CHECKING",
    "سكانبي_يكستيرنال_يكسبورتينج_TYPE_تشيكينج": "scanpy.external.exporting.TYPE_CHECKING",
}

IMPORT_MODULES = ['scanpy', 'scanpy.cli', 'scanpy.external.exporting', 'scanpy.external.pl', 'scanpy.get.get', 'scanpy.logging', 'scanpy.neighbors', 'scanpy.plotting.palettes', 'scanpy.readwrite', 'scanpy.tools']
IMPORT_CHECK = r"(?<![\w.])(?:scanpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCANPY_HELP = [
    "# scanpy - مكتبة scanpy للغة APL",
]

_SCANPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scanpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCANPY_CONSTS:
        return SCANPY_CONSTS[word]
    if word in SCANPY_FUNCS:
        return SCANPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCANPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCANPY_TOKEN.sub(_scanpy_replace, text)
