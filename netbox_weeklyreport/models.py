from datetime import timedelta
from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel

class WeeklyReport(NetBoxModel):
    user = models.ForeignKey(
        to=User,
        on_delete=models.CASCADE,
        related_name='weekly_reports',
        verbose_name='汇报人'
    )
    start_date = models.DateField(
        verbose_name='周起始日期(周一)'
    )

    class Meta:
        ordering = ['-start_date', 'user']
        unique_together = ('user', 'start_date')

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} 的周报 ({self.start_date})"

    def get_absolute_url(self):
        return reverse('plugins:netbox_weeklyreport:weeklyreport', args=[self.pk])

    def save(self, *args, **kwargs):
        # 自动修正 start_date 为当周的周一
        if self.start_date:
            self.start_date = self.start_date - timedelta(days=self.start_date.weekday())
        super().save(*args, **kwargs)


class WeeklyReportItem(NetBoxModel):
    TASK_SOURCE_CHOICES = (
        ('daily', '日常工作'),
        ('special', '专项工作'),
    )
    STATUS_CHOICES = (
        ('completed', '已完成'),
        ('running', '进行中'),
        ('pending', '未开始'),
    )
    AUDIT_STATUS_CHOICES = (
        ('pending', '待审核'),
        ('done', '完成'),
        ('qualified', '达标'),
        ('unqualified', '未达标'),
    )

    report = models.ForeignKey(
        to=WeeklyReport,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='所属周报'
    )
    task_source = models.CharField(
        max_length=30,
        choices=TASK_SOURCE_CHOICES,
        default='daily',
        verbose_name='任务来源'
    )
    subject = models.CharField(
        max_length=255,
        verbose_name='主要工作内容'
    )
    target = models.CharField(
        max_length=255,
        verbose_name='本周目标'
    )
    completed_date = models.DateField(
        verbose_name='计划(要求)完成时间'
    )
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='完成情况'
    )
    description = models.TextField(
        verbose_name='情况说明'
    )
    audit_status = models.CharField(
        max_length=30,
        choices=AUDIT_STATUS_CHOICES,
        default='pending',
        verbose_name='部门审核'
    )
    comments = models.CharField(
        max_length=255,
        blank=True,
        default='',
        verbose_name='备注'
    )

    class Meta:
        ordering = ['report', 'id']
        permissions = [
            ("can_audit_weeklyreport", "Can audit weekly report"),
        ]

    def __str__(self):
        return f"{self.report} - 条目 #{self.pk}"

    def get_absolute_url(self):
        return reverse('plugins:netbox_weeklyreport:weeklyreportitem', args=[self.pk])
