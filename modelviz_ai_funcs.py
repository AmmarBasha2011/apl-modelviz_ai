"""مولّد تلقائياً — مكتبة modelviz_ai لـ APL.

مكتبة modelviz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية modelviz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MODELVIZ_AI_FUNCS = {
    "موديلفيز_بارسيرس_تف_بارسير_بارس_كيراس_موديل": "modelviz.parsers.tf_parser.parse_keras_model",
    "موديلفيز_بارسيرس_تف_بارسير_جلب_كيراس_سوماري": "modelviz.parsers.tf_parser.get_keras_summary",
    "موديلفيز_بارسيرس_تورتش_بارسير_بارس_بيتورتش_موديل": "modelviz.parsers.torch_parser.parse_pytorch_model",
    "موديلفيز_بارسيرس_تورتش_بارسير_جلب_بيتورتش_سوماري": "modelviz.parsers.torch_parser.get_pytorch_summary",
    "موديلفيز_بارسيرس_تورتش_بارسير_ديناميك_كونترول_فلو_خطأ": "modelviz.parsers.torch_parser.DynamicControlFlowError",
    "موديلفيز_بارسيرس_تورتش_بارسير_فوروارد_باس_خطأ": "modelviz.parsers.torch_parser.ForwardPassError",
    "موديلفيز_بارسيرس_فكس_تراسير_تراسينج_خطأ": "modelviz.parsers.fx_tracer.TracingError",
    "موديلفيز_بارسيرس_فكس_تراسير_تراك_بيتورتش_جراف": "modelviz.parsers.fx_tracer.trace_pytorch_graph",
    "موديلفيز_بارسيرس_فكس_تراسير_يملك_سكيب_كونيكتيونس": "modelviz.parsers.fx_tracer.has_skip_connections",
    "موديلفيز_جراف_بويلدير_جراف": "modelviz.graph.builder.Graph",
    "موديلفيز_جراف_بويلدير_جراف_بويلدير": "modelviz.graph.builder.GraphBuilder",
    "موديلفيز_جراف_بويلدير_جراف_بويلدير_بويلد": "modelviz.graph.builder.GraphBuilder.build",
    "موديلفيز_جراف_بويلدير_يدج": "modelviz.graph.builder.Edge",
    "موديلفيز_جراف_لير_نود_لير_نود": "modelviz.graph.layer_node.LayerNode",
    "موديلفيز_رينديريرس_بلوتلي_رينديرير_ريندير_3_د_إلى_ملف": "modelviz.renderers.plotly_renderer.render_3d_to_file",
    "موديلفيز_رينديريرس_بلوتلي_رينديرير_ريندير_جراف_3_د": "modelviz.renderers.plotly_renderer.render_graph_3d",
    "موديلفيز_رينديريرس_ثريجس_رينديرير_ريندير_ثريجس": "modelviz.renderers.threejs_renderer.render_threejs",
    "موديلفيز_رينديريرس_ثريجس_رينديرير_ريندير_ثريجس_إلى_ملف": "modelviz.renderers.threejs_renderer.render_threejs_to_file",
    "موديلفيز_رينديريرس_جرافيز_رينديرير_ريندير_إلى_ملف": "modelviz.renderers.graphviz_renderer.render_to_file",
    "موديلفيز_رينديريرس_جرافيز_رينديرير_ريندير_جراف": "modelviz.renderers.graphviz_renderer.render_graph",
    "موديلفيز_وتيلس_جراوبينج_جمّع_ليرس": "modelviz.utils.grouping.group_layers",
    "موديلفيز_وتيلس_فراميورك_ديتيكت_ديتيكت_فراميورك": "modelviz.utils.framework_detect.detect_framework",
    "موديلفيز_وتيلس_فراميورك_ديتيكت_هل_فراميورك_افيلابل": "modelviz.utils.framework_detect.is_framework_available",
}

MODELVIZ_AI_CONSTS = {
    "موديلفيز_رينديريرس_جرافيز_رينديرير_FONT_COLOR_DARK": "modelviz.renderers.graphviz_renderer.FONT_COLOR_DARK",
    "موديلفيز_رينديريرس_جرافيز_رينديرير_FONT_COLOR_LIGHT": "modelviz.renderers.graphviz_renderer.FONT_COLOR_LIGHT",
}

IMPORT_MODULES = ['modelviz', 'modelviz.graph.builder', 'modelviz.graph.layer_node', 'modelviz.parsers.fx_tracer', 'modelviz.parsers.tf_parser', 'modelviz.parsers.torch_parser', 'modelviz.renderers.graphviz_renderer', 'modelviz.renderers.plotly_renderer', 'modelviz.renderers.threejs_renderer', 'modelviz.utils.framework_detect', 'modelviz.utils.grouping', 'modelviz.visualize']
IMPORT_CHECK = r"(?<![\w.])(?:modelviz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MODELVIZ_AI_HELP = [
    "# modelviz_ai - مكتبة modelviz للغة APL",
]

_MODELVIZ_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _modelviz_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MODELVIZ_AI_CONSTS:
        return MODELVIZ_AI_CONSTS[word]
    if word in MODELVIZ_AI_FUNCS:
        return MODELVIZ_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MODELVIZ_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MODELVIZ_AI_TOKEN.sub(_modelviz_ai_replace, text)
