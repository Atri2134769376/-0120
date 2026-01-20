import pandas as pd

# Define the schema structure
tables = {
    "sys_user": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("user_name", "VARCHAR", "50", "NO", "", "用户名称"),
        ("login_name", "VARCHAR", "50", "NO", "", "登录账号"),
        ("password", "VARCHAR", "100", "NO", "", "加密密码"),
        ("email", "VARCHAR", "100", "YES", "", "电子邮箱"),
        ("mobile", "VARCHAR", "20", "YES", "", "手机号码"),
        ("status", "TINYINT", "1", "NO", "1", "状态: 0禁用, 1启用"),
        ("project_id", "BIGINT", "20", "YES", "", "所属项目ID (关联sys_project)"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
        ("update_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "更新时间"),
    ],
    "sys_project": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("name", "VARCHAR", "100", "NO", "", "项目名称"),
        ("code", "VARCHAR", "50", "YES", "", "项目代码"),
        ("location", "VARCHAR", "255", "YES", "", "项目位置"),
        ("image_url", "VARCHAR", "255", "YES", "", "项目封面图"),
        ("status", "VARCHAR", "20", "NO", "'正常'", "状态: 正常, 维保期等"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "sys_log": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("operator_id", "BIGINT", "20", "YES", "", "操作人ID"),
        ("operator_name", "VARCHAR", "50", "YES", "", "操作人姓名快照"),
        ("module", "VARCHAR", "50", "YES", "", "操作模块"),
        ("action_type", "VARCHAR", "50", "YES", "", "操作类型"),
        ("content", "TEXT", "", "YES", "", "操作内容"),
        ("ip_address", "VARCHAR", "50", "YES", "", "操作IP"),
        ("result", "VARCHAR", "20", "YES", "", "操作结果: 成功, 失败"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "操作时间"),
    ],
    "device_model": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("type_name", "VARCHAR", "50", "NO", "", "设备类型 (如: 风机)"),
        ("model_name", "VARCHAR", "100", "NO", "", "设备型号 (如: FJ-DC-001)"),
        ("remark", "VARCHAR", "255", "YES", "", "备注"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "device": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("project_id", "BIGINT", "20", "NO", "", "所属项目ID"),
        ("model_id", "BIGINT", "20", "YES", "", "设备型号ID"),
        ("code", "VARCHAR", "50", "NO", "", "设备编号"),
        ("name", "VARCHAR", "100", "NO", "", "设备名称"),
        ("location", "VARCHAR", "100", "YES", "", "安装位置"),
        ("install_date", "DATE", "", "YES", "", "安装日期"),
        ("status", "VARCHAR", "20", "NO", "'离线'", "状态: 在线, 离线, 未知"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "collection_point": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("model_id", "BIGINT", "20", "YES", "", "关联型号ID (模板配置)"),
        ("device_id", "BIGINT", "20", "YES", "", "关联设备ID (特定配置，若为空则使用型号模板)"),
        ("code", "VARCHAR", "50", "YES", "", "采集点编号"),
        ("name", "VARCHAR", "100", "YES", "", "采集点名称"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "indicator": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("point_id", "BIGINT", "20", "NO", "", "所属采集点ID"),
        ("name", "VARCHAR", "50", "NO", "", "指标名称 (如: 电压)"),
        ("unit", "VARCHAR", "20", "YES", "", "单位 (如: V)"),
        ("range_min", "DOUBLE", "", "YES", "", "量程下限"),
        ("range_max", "DOUBLE", "", "YES", "", "量程上限"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "device_data_history": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("device_id", "BIGINT", "20", "NO", "", "设备ID"),
        ("indicator_id", "BIGINT", "20", "NO", "", "指标ID"),
        ("value", "DOUBLE", "", "NO", "", "采集值"),
        ("collect_time", "DATETIME", "", "NO", "", "采集时间"),
    ],
    "alarm_contact": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("name", "VARCHAR", "50", "NO", "", "联系人姓名"),
        ("phone", "VARCHAR", "20", "YES", "", "手机号"),
        ("email", "VARCHAR", "100", "YES", "", "邮箱"),
        ("webhook_url", "VARCHAR", "255", "YES", "", "Webhook地址"),
        ("company", "VARCHAR", "100", "YES", "", "所属企业"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "alarm_group": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("name", "VARCHAR", "50", "NO", "", "组名称"),
        ("remark", "VARCHAR", "255", "YES", "", "备注"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "alarm_group_rel": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("group_id", "BIGINT", "20", "NO", "", "组ID"),
        ("contact_id", "BIGINT", "20", "NO", "", "联系人ID"),
    ],
    "alarm_rule": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("name", "VARCHAR", "100", "NO", "", "规则名称"),
        ("rule_type", "VARCHAR", "20", "NO", "", "类型: device(设备告警), offline(离线告警)"),
        ("alarm_level", "VARCHAR", "20", "NO", "'reminder'", "级别: reminder, warning, fatal"),
        ("trigger_count", "INT", "", "YES", "1", "连续触发次数阈值"),
        ("offline_duration", "INT", "", "YES", "", "离线时长阈值(秒)，仅rule_type=offline有效"),
        ("notification_enabled", "TINYINT", "1", "NO", "1", "是否开启通知"),
        ("contact_group_id", "BIGINT", "20", "YES", "", "通知联系人组ID"),
        ("message_template", "VARCHAR", "500", "YES", "", "消息模板"),
        ("status", "TINYINT", "1", "NO", "1", "启用状态"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "alarm_rule_condition": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("rule_id", "BIGINT", "20", "NO", "", "规则ID"),
        ("indicator_id", "BIGINT", "20", "YES", "", "指标ID"),
        ("operator", "VARCHAR", "10", "NO", "", "运算符: >, <, =, >=, <="),
        ("threshold_value", "DOUBLE", "", "NO", "", "阈值"),
        ("logic_operator", "VARCHAR", "10", "YES", "AND", "与下一条件的逻辑关系: AND, OR"),
        ("sort_order", "INT", "", "NO", "0", "排序"),
    ],
    "alarm_record": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("device_id", "BIGINT", "20", "NO", "", "设备ID"),
        ("rule_id", "BIGINT", "20", "YES", "", "触发规则ID"),
        ("alarm_level", "VARCHAR", "20", "YES", "", "当时告警级别"),
        ("alarm_content", "VARCHAR", "255", "YES", "", "告警内容快照"),
        ("trigger_time", "DATETIME", "", "NO", "", "触发时间"),
        ("recover_time", "DATETIME", "", "YES", "", "恢复时间"),
        ("status", "VARCHAR", "20", "NO", "'unhandled'", "状态: unhandled, handled"),
        ("handler_id", "BIGINT", "20", "YES", "", "处理人ID"),
        ("handle_note", "TEXT", "", "YES", "", "处理备注"),
        ("handle_time", "DATETIME", "", "YES", "", "处理时间"),
    ],
    "maintenance_plan": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("name", "VARCHAR", "100", "NO", "", "计划名称"),
        ("cycle_type", "VARCHAR", "20", "NO", "", "周期: daily, weekly, monthly, quarterly"),
        ("object_type", "VARCHAR", "20", "NO", "", "对象类型: all, specific"),
        ("status", "TINYINT", "1", "NO", "1", "状态: 1启用, 0禁用"),
        ("next_execute_time", "DATE", "", "YES", "", "下次执行日期"),
        ("remark", "VARCHAR", "255", "YES", "", "备注"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "maintenance_plan_device": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("plan_id", "BIGINT", "20", "NO", "", "计划ID"),
        ("device_id", "BIGINT", "20", "NO", "", "设备ID"),
    ],
    "maintenance_order": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("plan_id", "BIGINT", "20", "YES", "", "关联计划ID"),
        ("order_no", "VARCHAR", "50", "NO", "", "工单编号"),
        ("status", "VARCHAR", "20", "NO", "'pending'", "状态: pending, auditing, passed, rejected"),
        ("handler_id", "BIGINT", "20", "YES", "", "负责人ID"),
        ("schedule_time", "DATE", "", "YES", "", "计划执行日期"),
        ("finish_time", "DATETIME", "", "YES", "", "实际完成时间"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ],
    "maintenance_order_result": [
        ("id", "BIGINT", "20", "NO", "Auto Increment", "主键ID"),
        ("order_id", "BIGINT", "20", "NO", "", "工单ID"),
        ("device_id", "BIGINT", "20", "NO", "", "设备ID"),
        ("check_result", "VARCHAR", "20", "YES", "", "检查结果: Normal, Abnormal"),
        ("description", "TEXT", "", "YES", "", "结果描述"),
        ("image_urls", "TEXT", "", "YES", "", "图片附件(JSON数组)"),
        ("create_time", "DATETIME", "", "YES", "CURRENT_TIMESTAMP", "创建时间"),
    ]
}

# Create a Pandas Excel Writer
writer = pd.ExcelWriter('数据库表结构设计.xlsx', engine='openpyxl')

# Iterate through tables and write to sheets
for table_name, columns in tables.items():
    df = pd.DataFrame(columns, columns=["字段名", "类型", "长度", "允许空", "默认值", "注释"])
    # Write each table to a separate sheet? Or all in one sheet? 
    # Usually separate sheets or one big sheet with headers. 
    # Let's do one sheet with sections for readability as "Schema Overview"
    pass

# Strategy: Create one main "Overview" sheet with all tables listed sequentially
all_data = []
for table_name, columns in tables.items():
    all_data.append(["表名: " + table_name, "", "", "", "", ""])
    all_data.append(["字段名", "类型", "长度", "允许空", "默认值", "注释"])
    all_data.extend(columns)
    all_data.append(["", "", "", "", "", ""]) # Empty row for spacing

df_all = pd.DataFrame(all_data, columns=["A", "B", "C", "D", "E", "F"])
df_all.to_excel(writer, sheet_name='数据库设计', index=False, header=False)

writer.close()
print("Excel file generated successfully.")
