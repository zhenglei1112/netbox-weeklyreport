import django_tables2 as tables
from django.utils.safestring import mark_safe
from netbox.tables import NetBoxTable, columns
from .models import WeeklyReport, WeeklyReportItem

class WeeklyReportTable(NetBoxTable):
    user = tables.Column(
        linkify=True,
        verbose_name='汇报人'
    )
    start_date = tables.Column(
        linkify=True,
        verbose_name='周起始日期(周一)'
    )
    item_count = tables.Column(
        empty_values=(),
        verbose_name='工作条目数'
    )
    actions = columns.ActionsColumn(
        actions=('edit', 'delete')
    )

    class Meta(NetBoxTable.Meta):
        model = WeeklyReport
        fields = ('start_date', 'user', 'item_count', 'created', 'last_updated', 'actions')
        default_columns = ('start_date', 'user', 'item_count', 'actions')

    def render_item_count(self, record):
        return record.items.count()


class WeeklyReportItemTable(NetBoxTable):
    task_source = tables.Column(verbose_name='任务来源')
    subject = tables.Column(verbose_name='主要工作内容')
    target = tables.Column(verbose_name='本周目标')
    completed_date = tables.Column(verbose_name='计划完成时间')
    status = tables.Column(verbose_name='完成情况')
    audit_status = tables.Column(verbose_name='部门审核')
    actions = columns.ActionsColumn(
        actions=('edit', 'delete')
    )

    class Meta(NetBoxTable.Meta):
        model = WeeklyReportItem
        fields = (
            'report', 'task_source', 'subject', 'target', 
            'completed_date', 'status', 'audit_status', 'comments', 'actions'
        )
        default_columns = (
            'task_source', 'subject', 'target', 
            'completed_date', 'status', 'audit_status', 'actions'
        )

    def render_audit_status(self, value, record):
        badge_classes = {
            'pending': 'bg-secondary',
            'done': 'bg-primary',
            'qualified': 'bg-success',
            'unqualified': 'bg-danger'
        }
        badge_class = badge_classes.get(value, 'bg-secondary')
        display_name = record.get_audit_status_display()
        return mark_safe(f'<span class="badge {badge_class}">{display_name}</span>')
