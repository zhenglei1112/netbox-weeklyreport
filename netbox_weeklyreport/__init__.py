from netbox.plugins import PluginConfig

class NetBoxWeeklyReportConfig(PluginConfig):
    name = 'netbox_weeklyreport'
    verbose_name = '周报管理'
    description = '用于记录和管理用户工作周报的 NetBox 插件'
    version = '0.1'
    base_url = 'weekly-report'

config = NetBoxWeeklyReportConfig
