from django import forms
from django.contrib.auth.models import User
from utilities.forms.fields import DynamicModelChoiceField
from netbox.forms import NetBoxModelForm
from .models import WeeklyReport, WeeklyReportItem

class WeeklyReportForm(NetBoxModelForm):
    user = DynamicModelChoiceField(
        queryset=User.objects.all(),
        label='汇报人'
    )

    class Meta:
        model = WeeklyReport
        fields = ('user', 'start_date', 'tags')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # 如果是新建周报，默认将汇报人设置为当前用户
        if not self.instance.pk and self.request:
            self.initial['user'] = self.request.user.pk


class WeeklyReportItemForm(NetBoxModelForm):
    class Meta:
        model = WeeklyReportItem
        fields = (
            'report', 'task_source', 'subject', 'target', 
            'completed_date', 'status', 'description', 
            'audit_status', 'comments', 'tags'
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # 自动绑定并通过参数锁定周报外键
        if self.request and 'report' in self.request.GET:
            report_id = self.request.GET.get('report')
            self.initial['report'] = report_id
            self.fields['report'].disabled = True

        # 权限拦截逻辑
        user = self.request.user if self.request else None
        has_audit_perm = user.has_perm('netbox_weeklyreport.can_audit_weeklyreport') if user else False

        if not has_audit_perm:
            # 普通员工不可修改审核状态
            self.fields['audit_status'].disabled = True
            # 若为新建，强制锁死为待审核
            if not self.instance.pk:
                self.initial['audit_status'] = 'pending'

    def clean_audit_status(self):
        """
        双重安全校验：若普通用户恶意篡改或构建提交数据，在后端直接重置为原值
        """
        data = self.cleaned_data.get('audit_status')
        user = self.request.user if self.request else None
        has_audit_perm = user.has_perm('netbox_weeklyreport.can_audit_weeklyreport') if user else False

        if not has_audit_perm:
            if self.instance.pk:
                # 如果是修改已存在的明细，恢复原数据中的审核值
                return self.instance.audit_status
            else:
                # 新建，强制为 pending
                return 'pending'
        return data
