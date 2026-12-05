# مكتبة geoarrow_types للغة APL

مكتبة geoarrow للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `geoarrow`.

## التثبيت

```
عمار مكتبة تحميل geoarrow_types
```

أو من داخل مشروعك:

```apl
استورد geoarrow
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `geoarrow`، فلازم تكون متسطبة:

```
pip install geoarrow-types
```

## الكلمات اللي بتضيفها

**109 عنصراً عربياً** (الدوال: 109، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيورو_أنواع_كرس_إنشاء` | `geoarrow.types.crs.create` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس` | `geoarrow.types.crs.ProjJsonCrs` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون` | `geoarrow.types.crs.ProjJsonCrs.to_json` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_جسون_قاموس` | `geoarrow.types.crs.ProjJsonCrs.to_json_dict` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس_إلى_وكت` | `geoarrow.types.crs.ProjJsonCrs.to_wkt` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون` | `geoarrow.types.crs.ProjJsonCrs.from_json` | دالة |
| `جيورو_أنواع_كرس_بروج_جسون_كرس_فروم_جسون_قاموس` | `geoarrow.types.crs.ProjJsonCrs.from_json_dict` | دالة |
| `جيورو_أنواع_كرس_كرس` | `geoarrow.types.crs.Crs` | دالة |
| `جيورو_أنواع_كرس_كرس_إلى_جسون` | `geoarrow.types.crs.Crs.to_json` | دالة |
| `جيورو_أنواع_كرس_كرس_إلى_جسون_قاموس` | `geoarrow.types.crs.Crs.to_json_dict` | دالة |
| `جيورو_أنواع_كرس_كرس_فروم_جسون` | `geoarrow.types.crs.Crs.from_json` | دالة |
| `جيورو_أنواع_كرس_كرس_فروم_جسون_قاموس` | `geoarrow.types.crs.Crs.from_json_dict` | دالة |
| `جيورو_أنواع_كرس_نص_كرس` | `geoarrow.types.crs.StringCrs` | دالة |
| `جيورو_أنواع_كرس_نص_كرس_إلى_جسون` | `geoarrow.types.crs.StringCrs.to_json` | دالة |
| `جيورو_أنواع_كرس_نص_كرس_إلى_جسون_قاموس` | `geoarrow.types.crs.StringCrs.to_json_dict` | دالة |
| `جيورو_أنواع_كرس_نص_كرس_إلى_وكت` | `geoarrow.types.crs.StringCrs.to_wkt` | دالة |
| `جيورو_أنواع_كرس_نص_كرس_فروم_جسون` | `geoarrow.types.crs.StringCrs.from_json` | دالة |
| `جيورو_أنواع_كرس_نص_كرس_فروم_جسون_قاموس` | `geoarrow.types.crs.StringCrs.from_json_dict` | دالة |
| `جيورو_أنواع_كرس_ونسبيسيفيد_كرس` | `geoarrow.types.crs.UnspecifiedCrs` | دالة |
| `جيورو_أنواع_كونستانتس_جيوميتري_نوع` | `geoarrow.types.constants.GeometryType` | دالة |
| `جيورو_أنواع_كونستانتس_ديمينسيونس` | `geoarrow.types.constants.Dimensions` | دالة |
| `جيورو_أنواع_كونستانتس_ديمينسيونس_عدد` | `geoarrow.types.constants.Dimensions.count` | دالة |
| `جيورو_أنواع_كونستانتس_كورد_نوع` | `geoarrow.types.constants.CoordType` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم` | `geoarrow.types.constants.TypeSpecEnum` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_إنشاء` | `geoarrow.types.constants.TypeSpecEnum.create` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك` | `geoarrow.types.constants.TypeSpecEnum.coalesce` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كوليسك_ونسبيسيفيد` | `geoarrow.types.constants.TypeSpecEnum.coalesce_unspecified` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_كومون` | `geoarrow.types.constants.TypeSpecEnum.common` | دالة |
| `جيورو_أنواع_كونستانتس_نوع_سبيك_ينوم_هل_سبيسيفيد` | `geoarrow.types.constants.TypeSpecEnum.is_specified` | دالة |
| `جيورو_أنواع_كونستانتس_يدج_نوع` | `geoarrow.types.constants.EdgeType` | دالة |
| `جيورو_أنواع_كونستانتس_ينكودينج` | `geoarrow.types.constants.Encoding` | دالة |
| `جيورو_أنواع_كونستانتس_ينكودينج_هل_سيرياليزيد` | `geoarrow.types.constants.Encoding.is_serialized` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوكس_نوع` | `geoarrow.types.type_pyarrow.BoxType` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوكس_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.BoxType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوليجون_نوع` | `geoarrow.types.type_pyarrow.PolygonType` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوليجون_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.PolygonType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوينت_نوع` | `geoarrow.types.type_pyarrow.PointType` | دالة |
| `جيورو_أنواع_نوع_بيارو_بوينت_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.PointType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_اتحاد_نوع` | `geoarrow.types.type_pyarrow.GeometryUnionType` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_كوليكتيون_اتحاد_نوع` | `geoarrow.types.type_pyarrow.GeometryCollectionUnionType` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع` | `geoarrow.types.type_pyarrow.GeometryExtensionType` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_إلى_بانداس_دتيب` | `geoarrow.types.type_pyarrow.GeometryExtensionType.to_pandas_dtype` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.GeometryExtensionType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_وراب_اري` | `geoarrow.types.type_pyarrow.GeometryExtensionType.wrap_array` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_جيوميتري_نوع` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_geometry_type` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ديمينسيونس` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_dimensions` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كرس` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_crs` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_كورد_نوع` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_coord_type` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_ميتاداتا` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_metadata` | دالة |
| `جيورو_أنواع_نوع_بيارو_جيوميتري_يكستينسيون_نوع_ويث_يدج_نوع` | `geoarrow.types.type_pyarrow.GeometryExtensionType.with_edge_type` | دالة |
| `جيورو_أنواع_نوع_بيارو_ريجيستير_يكستينسيون_أنواع` | `geoarrow.types.type_pyarrow.register_extension_types` | دالة |
| `جيورو_أنواع_نوع_بيارو_ريجيستيريد_يكستينسيون_أنواع` | `geoarrow.types.type_pyarrow.registered_extension_types` | دالة |
| `جيورو_أنواع_نوع_بيارو_ستوراج_نوع` | `geoarrow.types.type_pyarrow.storage_type` | دالة |
| `جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع` | `geoarrow.types.type_pyarrow.LinestringType` | دالة |
| `جيورو_أنواع_نوع_بيارو_لينيسترينج_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.LinestringType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع` | `geoarrow.types.type_pyarrow.MultiPolygonType` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_بوليجون_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.MultiPolygonType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع` | `geoarrow.types.type_pyarrow.MultiPointType` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_بوينت_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.MultiPointType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع` | `geoarrow.types.type_pyarrow.MultiLinestringType` | دالة |
| `جيورو_أنواع_نوع_بيارو_مولتي_لينيسترينج_نوع_فروم_جيوبوفيرس` | `geoarrow.types.type_pyarrow.MultiLinestringType.from_geobuffers` | دالة |
| `جيورو_أنواع_نوع_بيارو_وكب_نوع` | `geoarrow.types.type_pyarrow.WkbType` | دالة |
| `جيورو_أنواع_نوع_بيارو_وكت_نوع` | `geoarrow.types.type_pyarrow.WktType` | دالة |
| `جيورو_أنواع_نوع_بيارو_ونريجيستير_يكستينسيون_أنواع` | `geoarrow.types.type_pyarrow.unregister_extension_types` | دالة |
| `جيورو_أنواع_نوع_بيارو_ونريجيستيريد_يكستينسيون_أنواع` | `geoarrow.types.type_pyarrow.unregistered_extension_types` | دالة |
| `جيورو_أنواع_نوع_بيارو_يكستينسيون_أنواع_ريجيستيريد` | `geoarrow.types.type_pyarrow.extension_types_registered` | دالة |
| `جيورو_أنواع_نوع_بيارو_يكستينسيون_نوع` | `geoarrow.types.type_pyarrow.extension_type` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور` | `geoarrow.pandas.lib.GeoArrowAccessor` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_إجمالي_باوندس` | `geoarrow.pandas.lib.GeoArrowAccessor.total_bounds` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_إلى_جيوبانداس` | `geoarrow.pandas.lib.GeoArrowAccessor.to_geopandas` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_جيورو` | `geoarrow.pandas.lib.GeoArrowAccessor.as_geoarrow` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_وكب` | `geoarrow.pandas.lib.GeoArrowAccessor.as_wkb` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_اس_وكت` | `geoarrow.pandas.lib.GeoArrowAccessor.as_wkt` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_بارس_كل` | `geoarrow.pandas.lib.GeoArrowAccessor.parse_all` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_باوندس` | `geoarrow.pandas.lib.GeoArrowAccessor.bounds` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_بوينت_كوردس` | `geoarrow.pandas.lib.GeoArrowAccessor.point_coords` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_فورمات_وكب` | `geoarrow.pandas.lib.GeoArrowAccessor.format_wkb` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_فورمات_وكت` | `geoarrow.pandas.lib.GeoArrowAccessor.format_wkt` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_جيوميتري_نوع` | `geoarrow.pandas.lib.GeoArrowAccessor.with_geometry_type` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_ديمينسيونس` | `geoarrow.pandas.lib.GeoArrowAccessor.with_dimensions` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_كرس` | `geoarrow.pandas.lib.GeoArrowAccessor.with_crs` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_كورد_نوع` | `geoarrow.pandas.lib.GeoArrowAccessor.with_coord_type` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_اكسيسور_ويث_يدج_نوع` | `geoarrow.pandas.lib.GeoArrowAccessor.with_edge_type` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري` | `geoarrow.pandas.lib.GeoArrowExtensionArray` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_إلى_نومبي` | `geoarrow.pandas.lib.GeoArrowExtensionArray.to_numpy` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_انسخ` | `geoarrow.pandas.lib.GeoArrowExtensionArray.copy` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_خذ` | `geoarrow.pandas.lib.GeoArrowExtensionArray.take` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_اري_يسنا` | `geoarrow.pandas.lib.GeoArrowExtensionArray.isna` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب` | `geoarrow.pandas.lib.GeoArrowExtensionDtype` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب_كونستروكت_اري_نوع` | `geoarrow.pandas.lib.GeoArrowExtensionDtype.construct_array_type` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_دتيب_كونستروكت_فروم_نص` | `geoarrow.pandas.lib.GeoArrowExtensionDtype.construct_from_string` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_سكالار` | `geoarrow.pandas.lib.GeoArrowExtensionScalar` | دالة |
| `جيورو_بانداس_ليب_جيو_ارو_يكستينسيون_سكالار_إلى_شابيلي` | `geoarrow.pandas.lib.GeoArrowExtensionScalar.to_shapely` | دالة |
| `جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت` | `geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset` | دالة |
| `جيورو_بيارو_داتاسيت_باركويت_رو_جمّع_جيو_داتاسيت_إنشاء` | `geoarrow.pyarrow.dataset.ParquetRowGroupGeoDataset.create` | دالة |
| `جيورو_بيارو_داتاسيت_جيو_داتاسيت` | `geoarrow.pyarrow.dataset.GeoDataset` | دالة |
| `جيورو_بيارو_داتاسيت_جيو_داتاسيت_إلى_تابل` | `geoarrow.pyarrow.dataset.GeoDataset.to_table` | دالة |
| `جيورو_بيارو_داتاسيت_جيو_داتاسيت_جلب_فراجمينتس` | `geoarrow.pyarrow.dataset.GeoDataset.get_fragments` | دالة |
| `جيورو_بيارو_داتاسيت_جيو_داتاسيت_صفّي_فراجمينتس` | `geoarrow.pyarrow.dataset.GeoDataset.filter_fragments` | دالة |
| `جيورو_بيارو_داتاسيت_جيو_داتاسيت_فهرس_فراجمينتس` | `geoarrow.pyarrow.dataset.GeoDataset.index_fragments` | دالة |
| `جيورو_بيارو_داتاسيت_داتاسيت` | `geoarrow.pyarrow.dataset.dataset` | دالة |
| `جيورو_بيارو_يو_اقرأ_بيوجريو_تابل` | `geoarrow.pyarrow.io.read_pyogrio_table` | دالة |
| `جيورو_بيارو_يو_اقرأ_جيوباركويت_تابل` | `geoarrow.pyarrow.io.read_geoparquet_table` | دالة |
| `جيورو_بيارو_يو_اكتب_جيوباركويت_تابل` | `geoarrow.pyarrow.io.write_geoparquet_table` | دالة |
| `جيورو_بيارو_يو_جيوباركويت_ينكودينج_جيورو` | `geoarrow.pyarrow.io.geoparquet_encoding_geoarrow` | دالة |
| `جيورو_ك_أنواع_ارو_إلى_نوع_سبيك` | `geoarrow.c.types.arrow_to_type_spec` | دالة |
| `جيورو_ك_أنواع_نوع_سبيك_إلى_ارو` | `geoarrow.c.types.type_spec_to_arrow` | دالة |
| `جيورو_ك_كيرنيل_اجريجات_فونكتيون` | `geoarrow.c.kernel.AggregateFunction` | دالة |
| `جيورو_ك_كيرنيل_سكالار_فونكتيون` | `geoarrow.c.kernel.ScalarFunction` | دالة |
