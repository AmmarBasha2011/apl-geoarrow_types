"""مولّد تلقائياً — مكتبة geoarrow_types لـ APL.

مكتبة geoarrow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geoarrow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEOARROW_TYPES_FUNCS = {
    "جيورو_أنواع_كرس_إنشاء": "geoarrow.types.crs.create",
    "جيورو_أنواع_كرس_بروج_جسون_كرس": "geoarrow.types.crs.ProjJsonCrs",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون": "geoarrow.types.crs.ProjJsonCrs.to_json",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.ProjJsonCrs.to_json_dict",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_وكت": "geoarrow.types.crs.ProjJsonCrs.to_wkt",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون": "geoarrow.types.crs.ProjJsonCrs.from_json",
    "جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.ProjJsonCrs.from_json_dict",
    "جيورو_أنواع_كرس_كرس": "geoarrow.types.crs.Crs",
    "جيورو_أنواع_كرس_كرس_إلى_جسون": "geoarrow.types.crs.Crs.to_json",
    "جيورو_أنواع_كرس_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.Crs.to_json_dict",
    "جيورو_أنواع_كرس_كرس_فروم_جسون": "geoarrow.types.crs.Crs.from_json",
    "جيورو_أنواع_كرس_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.Crs.from_json_dict",
    "جيورو_أنواع_كرس_نص_كرس": "geoarrow.types.crs.StringCrs",
    "جيورو_أنواع_كرس_نص_كرس_إلى_جسون": "geoarrow.types.crs.StringCrs.to_json",
    "جيورو_أنواع_كرس_نص_كرس_إلى_جسون_قاموس": "geoarrow.types.crs.StringCrs.to_json_dict",
    "جيورو_أنواع_كرس_نص_كرس_إلى_وكت": "geoarrow.types.crs.StringCrs.to_wkt",
    "جيورو_أنواع_كرس_نص_كرس_فروم_جسون": "geoarrow.types.crs.StringCrs.from_json",
    "جيورو_أنواع_كرس_نص_كرس_فروم_جسون_قاموس": "geoarrow.types.crs.StringCrs.from_json_dict",
    "جيورو_أنواع_كرس_ونسبيسيفيد_كرس": "geoarrow.types.crs.UnspecifiedCrs",
    "جيورو_أنواع_كونستانتس_جيوميتري_نوع": "geoarrow.types.constants.GeometryType",
    "جيورو_أنواع_كونستانتس_ديمينسيونس": "geoarrow.types.constants.Dimensions",
    "جيورو_أنواع_كونستانتس_ديمينسيونس_عدد": "geoarrow.types.constants.Dimensions.count",
    "جيورو_أنواع_كونستانتس_كورد_نوع": "geoarrow.types.constants.CoordType",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم": "geoarrow.types.constants.TypeSpecEnum",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_إنشاء": "geoarrow.types.constants.TypeSpecEnum.create",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك": "geoarrow.types.constants.TypeSpecEnum.coalesce",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك_ونسبيسيفيد": "geoarrow.types.constants.TypeSpecEnum.coalesce_unspecified",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كومون": "geoarrow.types.constants.TypeSpecEnum.common",
    "جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_هل_سبيسيفيد": "geoarrow.types.constants.TypeSpecEnum.is_specified",
    "جيورو_أنواع_كونستانتس_يدج_نوع": "geoarrow.types.constants.EdgeType",
    "جيورو_أنواع_كونستانتس_ينكودينج": "geoarrow.types.constants.Encoding",
    "جيورو_أنواع_كونستانتس_ينكودينج_هل_سيرياليزيد": "geoarrow.types.constants.Encoding.is_serialized",
    "جيورو_أنواع_نوع_بيارو_بوكس_نوع": "geoarrow.types.type_pyarrow.BoxType",
    "جيورو_أنواع_نوع_بيارو_بوكس_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.BoxType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_بوليجون_نوع": "geoarrow.types.type_pyarrow.PolygonType",
    "جيورو_أنواع_نوع_بيارو_بوليجون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.PolygonType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_بوينت_نوع": "geoarrow.types.type_pyarrow.PointType",
    "جيورو_أنواع_نوع_بيارو_بوينت_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.PointType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_اتحاد_نوع": "geoarrow.types.type_pyarrow.GeometryUnionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_كوليكتيون_اتحاد_نوع": "geoarrow.types.type_pyarrow.GeometryCollectionUnionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_إلى_بانداس_دتيب": "geoarrow.types.type_pyarrow.GeometryExtensionType.to_pandas_dtype",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.GeometryExtensionType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_وراب_اري": "geoarrow.types.type_pyarrow.GeometryExtensionType.wrap_array",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_جيوميتري_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_geometry_type",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ديمينسيونس": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_dimensions",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كرس": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_crs",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كورد_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_coord_type",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ميتاداتا": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_metadata",
    "جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_يدج_نوع": "geoarrow.types.type_pyarrow.GeometryExtensionType.with_edge_type",
    "جيورو_أنواع_نوع_بيارو_ريجيستير_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.register_extension_types",
    "جيورو_أنواع_نوع_بيارو_ريجيستيريد_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.registered_extension_types",
    "جيورو_أنواع_نوع_بيارو_ستوراج_نوع": "geoarrow.types.type_pyarrow.storage_type",
    "جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع": "geoarrow.types.type_pyarrow.LinestringType",
    "جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.LinestringType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع": "geoarrow.types.type_pyarrow.MultiPolygonType",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiPolygonType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع": "geoarrow.types.type_pyarrow.MultiPointType",
    "جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiPointType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع": "geoarrow.types.type_pyarrow.MultiLinestringType",
    "جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع_فروم_جيوبوفيرس": "geoarrow.types.type_pyarrow.MultiLinestringType.from_geobuffers",
    "جيورو_أنواع_نوع_بيارو_وكب_نوع": "geoarrow.types.type_pyarrow.WkbType",
    "جيورو_أنواع_نوع_بيارو_وكت_نوع": "geoarrow.types.type_pyarrow.WktType",
    "جيورو_أنواع_نوع_بيارو_ونريجيستير_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.unregister_extension_types",
    "جيورو_أنواع_نوع_بيارو_ونريجيستيريد_يكستينسيون_أنواع": "geoarrow.types.type_pyarrow.unregistered_extension_types",
    "جيورو_أنواع_نوع_بيارو_يكستينسيون_أنواع_ريجيستيريد": "geoarrow.types.type_pyarrow.extension_types_registered",
    "جيورو_أنواع_نوع_بيارو_يكستينسيون_نوع": "geoarrow.types.type_pyarrow.extension_type",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور": "geoarrow.pandas.lib.GeoArrowAccessor",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_إجمالي_باوندس": "geoarrow.pandas.lib.GeoArrowAccessor.total_bounds",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_إلى_جيوبانداس": "geoarrow.pandas.lib.GeoArrowAccessor.to_geopandas",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_جيورو": "geoarrow.pandas.lib.GeoArrowAccessor.as_geoarrow",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_وكب": "geoarrow.pandas.lib.GeoArrowAccessor.as_wkb",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_وكت": "geoarrow.pandas.lib.GeoArrowAccessor.as_wkt",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_بارس_كل": "geoarrow.pandas.lib.GeoArrowAccessor.parse_all",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_باوندس": "geoarrow.pandas.lib.GeoArrowAccessor.bounds",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_بوينت_كوردس": "geoarrow.pandas.lib.GeoArrowAccessor.point_coords",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_فورمات_وكب": "geoarrow.pandas.lib.GeoArrowAccessor.format_wkb",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_فورمات_وكت": "geoarrow.pandas.lib.GeoArrowAccessor.format_wkt",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_جيوميتري_نوع": "geoarrow.pandas.lib.GeoArrowAccessor.with_geometry_type",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_ديمينسيونس": "geoarrow.pandas.lib.GeoArrowAccessor.with_dimensions",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_كرس": "geoarrow.pandas.lib.GeoArrowAccessor.with_crs",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_كورد_نوع": "geoarrow.pandas.lib.GeoArrowAccessor.with_coord_type",
    "جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_يدج_نوع": "geoarrow.pandas.lib.GeoArrowAccessor.with_edge_type",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري": "geoarrow.pandas.lib.GeoArrowExtensionArray",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_إلى_نومبي": "geoarrow.pandas.lib.GeoArrowExtensionArray.to_numpy",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_انسخ": "geoarrow.pandas.lib.GeoArrowExtensionArray.copy",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_خذ": "geoarrow.pandas.lib.GeoArrowExtensionArray.take",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_يسنا": "geoarrow.pandas.lib.GeoArrowExtensionArray.isna",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب": "geoarrow.pandas.lib.GeoArrowExtensionDtype",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب_كونستروكت_اري_نوع": "geoarrow.pandas.lib.GeoArrowExtensionDtype.construct_array_type",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب_كونستروكت_فروم_نص": "geoarrow.pandas.lib.GeoArrowExtensionDtype.construct_from_string",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_سكالار": "geoarrow.pandas.lib.GeoArrowExtensionScalar",
    "جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_سكالار_إلى_شابيلي": "geoarrow.pandas.lib.GeoArrowExtensionScalar.to_shapely",
    "جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت": "geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset",
    "جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت_إنشاء": "geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset.create",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت": "geoarrow.pyarrow.dataset.GeoDataset",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_إلى_تابل": "geoarrow.pyarrow.dataset.GeoDataset.to_table",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_جلب_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.get_fragments",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_صفّي_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.filter_fragments",
    "جيورو_بيارو_داتاسيت_جيو_داتاسيت_فهرس_فراجمينتس": "geoarrow.pyarrow.dataset.GeoDataset.index_fragments",
    "جيورو_بيارو_داتاسيت_داتاسيت": "geoarrow.pyarrow.dataset.dataset",
    "جيورو_بيارو_يو_اقرأ_بيوجريو_تابل": "geoarrow.pyarrow.io.read_pyogrio_table",
    "جيورو_بيارو_يو_اقرأ_جيوباركويت_تابل": "geoarrow.pyarrow.io.read_geoparquet_table",
    "جيورو_بيارو_يو_اكتب_جيوباركويت_تابل": "geoarrow.pyarrow.io.write_geoparquet_table",
    "جيورو_بيارو_يو_جيوباركويت_ينكودينج_جيورو": "geoarrow.pyarrow.io.geoparquet_encoding_geoarrow",
    "جيورو_ك_أنواع_ارو_إلى_نوع_سبيك": "geoarrow.c.types.arrow_to_type_spec",
    "جيورو_ك_أنواع_نوع_سبيك_إلى_ارو": "geoarrow.c.types.type_spec_to_arrow",
    "جيورو_ك_كيرنيل_اجريجات_فونكتيون": "geoarrow.c.kernel.AggregateFunction",
    "جيورو_ك_كيرنيل_سكالار_فونكتيون": "geoarrow.c.kernel.ScalarFunction",
}

GEOARROW_TYPES_CONSTS = {
}

IMPORT_MODULES = ['geoarrow', 'geoarrow.c.kernel', 'geoarrow.c.types', 'geoarrow.pandas.lib', 'geoarrow.pyarrow.dataset', 'geoarrow.pyarrow.io', 'geoarrow.types.constants', 'geoarrow.types.crs', 'geoarrow.types.type_pyarrow', 'geoarrow.types.type_spec']
IMPORT_CHECK = r"(?<![\w.])(?:geoarrow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEOARROW_TYPES_HELP = [
    "# geoarrow_types - مكتبة geoarrow للغة APL",
]

_GEOARROW_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _geoarrow_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEOARROW_TYPES_CONSTS:
        return GEOARROW_TYPES_CONSTS[word]
    if word in GEOARROW_TYPES_FUNCS:
        return GEOARROW_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEOARROW_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEOARROW_TYPES_TOKEN.sub(_geoarrow_types_replace, text)
