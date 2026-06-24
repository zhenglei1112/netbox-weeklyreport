import django_filters
from django.contrib.auth.models import User
from netbox.filtersets import NetBoxModelFilterSet
from .models import WeeklyReport, WeeklyReportItem

class WeeklyReportFilterSet(NetBoxModelFilterSet):
    user_id = django_filters.ModelMultipleChoiceFilter(
        field_name='user',
        queryset=User.objects.all(),
        label='汇报人ID',
    )
    start_date = django_filters.DateFromToRangeFilter(
        label='周报范围',
    )

    class Meta:
        model = WeeklyReport
        fields = ('id', 'user_id', 'start_date')


class WeeklyReportItemFilterSet(NetBoxModelFilterSet):
    report_id = django_filters.ModelMultipleChoiceFilter(
        field_name='report',
        queryset=WeeklyReport.objects.all(),
        label='所属周报ID',
    )
    task_source = django_filters.ChoiceFilter(
        choices=WeeklyReportItem.TASK_SOURCE_CHOICES
    )
    status = django_filters.ChoiceFilter(
        choices=WeeklyReportItem.STATUS_CHOICES
    )
    audit_status = django_filters.ChoiceFilter(
        choices=WeeklyReportItem.AUDIT_STATUS_CHOICES
    )

    class Meta:
        model = WeeklyReportItem
        fields = ('id', 'report_id', 'task_source', 'status', 'audit_status')
