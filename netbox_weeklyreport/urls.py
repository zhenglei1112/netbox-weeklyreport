from django.urls import path
from netbox.views.generic import ObjectChangeLogView
from . import models, views

urlpatterns = (
    # WeeklyReport URLs
    path('weekly-reports/', views.WeeklyReportListView.as_view(), name='weeklyreport_list'),
    path('weekly-reports/add/', views.WeeklyReportEditView.as_view(), name='weeklyreport_add'),
    path('weekly-reports/<int:pk>/', views.WeeklyReportView.as_view(), name='weeklyreport'),
    path('weekly-reports/<int:pk>/edit/', views.WeeklyReportEditView.as_view(), name='weeklyreport_edit'),
    path('weekly-reports/<int:pk>/delete/', views.WeeklyReportDeleteView.as_view(), name='weeklyreport_delete'),
    path('weekly-reports/<int:pk>/changelog/', ObjectChangeLogView.as_view(), {'model': models.WeeklyReport}, name='weeklyreport_changelog'),

    # WeeklyReportItem URLs
    path('items/', views.WeeklyReportItemListView.as_view(), name='weeklyreportitem_list'),
    path('items/add/', views.WeeklyReportItemEditView.as_view(), name='weeklyreportitem_add'),
    path('items/<int:pk>/', views.WeeklyReportItemView.as_view(), name='weeklyreportitem'),
    path('items/<int:pk>/edit/', views.WeeklyReportItemEditView.as_view(), name='weeklyreportitem_edit'),
    path('items/<int:pk>/delete/', views.WeeklyReportItemDeleteView.as_view(), name='weeklyreportitem_delete'),
    path('items/<int:pk>/changelog/', ObjectChangeLogView.as_view(), {'model': models.WeeklyReportItem}, name='weeklyreportitem_changelog'),
)
