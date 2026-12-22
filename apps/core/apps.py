"""
The Kharka Resort - Base App Configuration.
Includes robust template Context shallow-copy preservation and Django Unfold compatibility.
"""

from django.apps import AppConfig
from django.template import context
import copy


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.core"
    verbose_name = "Core Resort Settings & Media"

    def ready(self):
        # 1. Root Cause Fix: Ensure BaseContext.__copy__ preserves all instance attributes (__dict__)
        # When context.new() is called, copy(self) is invoked. If __dict__ is not preserved,
        # critical attributes such as .template, .render_context, .request, .use_tz, and .use_l10n
        # are lost, resulting in AttributeError: 'RequestContext' object has no attribute 'template'.
        def _safe_context_copy(self):
            duplicate = object.__new__(self.__class__)
            duplicate.__dict__.update(self.__dict__)
            duplicate.dicts = self.dicts[:]
            return duplicate

        context.BaseContext.__copy__ = _safe_context_copy
        context.BaseContext._py314_patched = True

        # 2. Compatibility fix for Unfold RenderComponentNode context push in Django
        try:
            import unfold.templatetags.unfold as ut
            from django.template import RequestContext
            from django.template.loader import render_to_string

            if not getattr(ut.RenderComponentNode, "_patched_push", False):
                def _patched_render(self, ctx):
                    values = {
                        name: var.resolve(ctx) for name, var in self.extra_context.items()
                    }
                    request = ctx.request if isinstance(ctx, RequestContext) else None

                    if "component_class" in values:
                        values = ut.ComponentRegistry.create_instance(
                            values["component_class"], request=request
                        ).get_context_data(**values)

                    with ctx.push(**values):
                        children = self.nodelist.render(ctx)

                    if len(children) > 0:
                        values.update({"children": children})

                    if self.include_context:
                        values.update(ctx.flatten())

                    return render_to_string(self.template_name, request=request, context=values)

                ut.RenderComponentNode.render = _patched_render
                ut.RenderComponentNode._patched_push = True
        except Exception:
            pass
