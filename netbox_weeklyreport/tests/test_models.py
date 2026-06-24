from datetime import date
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.test import TestCase
from netbox_weeklyreport.models import WeeklyReport

class WeeklyReportModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')

    def test_start_date_auto_adjusts_to_monday(self):
        # 2026-06-24 是周三，应自动调整为 2026-06-22 周一
        report = WeeklyReport.objects.create(
            user=self.user,
            start_date=date(2026, 6, 24)
        )
        self.assertEqual(report.start_date, date(2026, 6, 22))

    def test_unique_user_and_start_date(self):
        # 创建首份周报
        WeeklyReport.objects.create(
            user=self.user,
            start_date=date(2026, 6, 22)
        )
        # 在同一周为同一用户尝试创建第二份，应触发 IntegrityError 异常
        with self.assertRaises(IntegrityError):
            WeeklyReport.objects.create(
                user=self.user,
                start_date=date(2026, 6, 23)  # 会自动修正为 2026-06-22，从而冲突
            )
