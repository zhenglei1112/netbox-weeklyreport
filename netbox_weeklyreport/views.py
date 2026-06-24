from django.db.models import Count
from netbox.views import generic
from utilities.views import register_model_view
from .models import WeeklyReport, WeeklyReportItem
from .forms import WeeklyReportForm, WeeklyReportItemForm
from .tables import WeeklyReportTable, WeeklyReportItemTable
from .filtersets import WeeklyReportFilterSet, WeeklyReportItemFilterSet

# --- WeeklyReport Views ---

@register_model_view(WeeklyReport)
class WeeklyReportView(generic.ObjectView):
    queryset = WeeklyReport.objects.all()

    def get_extra_context(self, request, instance):
        # 在详情页中加载子表的表格数据
        items = instance.items.all()
        table = WeeklyReportItemTable(items, user=request.user)
        table.configure(request)
        
        # 提供新增明细时的默认外键快捷跳转 URL 参数
        return {
            'items_table': table,
            'add_item_url': f"/plugins/weekly-report/items/add/?report={instance.pk}"
        }

class WeeklyReportListView(generic.ObjectListView):
    queryset = WeeklyReport.objects.annotate(
        _item_count=Count('items')
    )
    table = WeeklyReportTable
    filterset = WeeklyReportFilterSet

class WeeklyReportEditView(generic.ObjectEditView):
    queryset = WeeklyReport.objects.all()
    form = WeeklyReportForm

class WeeklyReportDeleteView(generic.ObjectDeleteView):
    queryset = WeeklyReport.objects.all()

# --- WeeklyReportItem Views ---

@register_model_view(WeeklyReportItem)
class WeeklyReportItemView(generic.ObjectView):
    queryset = WeeklyReportItem.objects.all()

class WeeklyReportItemListView(generic.ObjectListView):
    queryset = WeeklyReportItem.objects.all()
    table = WeeklyReportItemTable
    filterset = WeeklyReportItemFilterSet

class WeeklyReportItemEditView(generic.ObjectEditView):
    queryset = WeeklyReportItem.objects.all()
    form = WeeklyReportItemForm

class WeeklyReportItemDeleteView(generic.ObjectDeleteView):
    queryset = WeeklyReportItem.objects.all()
