Last updated: 2026-12-08

# مكتبة modelviz_ai للغة APL

مكتبة modelviz للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `modelviz`.

## التثبيت

```
عمار مكتبة تحميل modelviz_ai
```

أو من داخل مشروعك:

```apl
استورد modelviz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `modelviz`، فلازم تكون متسطبة:

```
pip install modelviz-ai
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 23، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موديلفيز_بارسيرس_تف_بارسير_بارس_كيراس_موديل` | `modelviz.parsers.tf_parser.parse_keras_model` | دالة |
| `موديلفيز_بارسيرس_تف_بارسير_جلب_كيراس_سوماري` | `modelviz.parsers.tf_parser.get_keras_summary` | دالة |
| `موديلفيز_بارسيرس_تورتش_بارسير_بارس_بيتورتش_موديل` | `modelviz.parsers.torch_parser.parse_pytorch_model` | دالة |
| `موديلفيز_بارسيرس_تورتش_بارسير_جلب_بيتورتش_سوماري` | `modelviz.parsers.torch_parser.get_pytorch_summary` | دالة |
| `موديلفيز_بارسيرس_تورتش_بارسير_ديناميك_كونترول_فلو_خطأ` | `modelviz.parsers.torch_parser.DynamicControlFlowError` | دالة |
| `موديلفيز_بارسيرس_تورتش_بارسير_فوروارد_باس_خطأ` | `modelviz.parsers.torch_parser.ForwardPassError` | دالة |
| `موديلفيز_بارسيرس_فكس_تراسير_تراسينج_خطأ` | `modelviz.parsers.fx_tracer.TracingError` | دالة |
| `موديلفيز_بارسيرس_فكس_تراسير_تراك_بيتورتش_جراف` | `modelviz.parsers.fx_tracer.trace_pytorch_graph` | دالة |
| `موديلفيز_بارسيرس_فكس_تراسير_يملك_سكيب_كونيكتيونس` | `modelviz.parsers.fx_tracer.has_skip_connections` | دالة |
| `موديلفيز_جراف_بويلدير_جراف` | `modelviz.graph.builder.Graph` | دالة |
| `موديلفيز_جراف_بويلدير_جراف_بويلدير` | `modelviz.graph.builder.GraphBuilder` | دالة |
| `موديلفيز_جراف_بويلدير_جراف_بويلدير_بويلد` | `modelviz.graph.builder.GraphBuilder.build` | دالة |
| `موديلفيز_جراف_بويلدير_يدج` | `modelviz.graph.builder.Edge` | دالة |
| `موديلفيز_جراف_لير_نود_لير_نود` | `modelviz.graph.layer_node.LayerNode` | دالة |
| `موديلفيز_رينديريرس_بلوتلي_رينديرير_ريندير_3_د_إلى_ملف` | `modelviz.renderers.plotly_renderer.render_3d_to_file` | دالة |
| `موديلفيز_رينديريرس_بلوتلي_رينديرير_ريندير_جراف_3_د` | `modelviz.renderers.plotly_renderer.render_graph_3d` | دالة |
| `موديلفيز_رينديريرس_ثريجس_رينديرير_ريندير_ثريجس` | `modelviz.renderers.threejs_renderer.render_threejs` | دالة |
| `موديلفيز_رينديريرس_ثريجس_رينديرير_ريندير_ثريجس_إلى_ملف` | `modelviz.renderers.threejs_renderer.render_threejs_to_file` | دالة |
| `موديلفيز_رينديريرس_جرافيز_رينديرير_ريندير_إلى_ملف` | `modelviz.renderers.graphviz_renderer.render_to_file` | دالة |
| `موديلفيز_رينديريرس_جرافيز_رينديرير_ريندير_جراف` | `modelviz.renderers.graphviz_renderer.render_graph` | دالة |
| `موديلفيز_وتيلس_جراوبينج_جمّع_ليرس` | `modelviz.utils.grouping.group_layers` | دالة |
| `موديلفيز_وتيلس_فراميورك_ديتيكت_ديتيكت_فراميورك` | `modelviz.utils.framework_detect.detect_framework` | دالة |
| `موديلفيز_وتيلس_فراميورك_ديتيكت_هل_فراميورك_افيلابل` | `modelviz.utils.framework_detect.is_framework_available` | دالة |
| `موديلفيز_رينديريرس_جرافيز_رينديرير_FONT_COLOR_DARK` | `modelviz.renderers.graphviz_renderer.FONT_COLOR_DARK` | ثابت |
| `موديلفيز_رينديريرس_جرافيز_رينديرير_FONT_COLOR_LIGHT` | `modelviz.renderers.graphviz_renderer.FONT_COLOR_LIGHT` | ثابت |
