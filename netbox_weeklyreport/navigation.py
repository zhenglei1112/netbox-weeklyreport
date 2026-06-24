from netbox.plugins import PluginMenu, PluginMenuItem, PluginMenuButton

weeklyreport_buttons = [
    PluginMenuButton(
        link='plugins:netbox_weeklyreport:weeklyreport_add',
        title='新建周报',
        icon_class='mdi mdi-plus-thick'
    )
]

weeklyreportitem_buttons = [
    PluginMenuButton(
        link='plugins:netbox_weeklyreport:weeklyreportitem_add',
        title='新建工作明细',
        icon_class='mdi mdi-plus-thick'
    )
]

menu_items = (
    PluginMenuItem(
        link='plugins:netbox_weeklyreport:weeklyreport_list',
        link_text='周报列表',
        buttons=weeklyreport_buttons
    ),
    PluginMenuItem(
        link='plugins:netbox_weeklyreport:weeklyreportitem_list',
        link_text='工作明细',
        buttons=weeklyreportitem_buttons
    ),
)

menu = PluginMenu(
    label='周报管理',
    icon_class='mdi mdi-clipboard-text-outline',
    groups=(
        ('周报录入', menu_items),
    )
)
