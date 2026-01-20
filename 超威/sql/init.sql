CREATE DATABASE IF NOT EXISTS chaowei_device;
USE chaowei_device;

DROP TABLE IF EXISTS device;
CREATE TABLE device (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  code VARCHAR(50) NOT NULL COMMENT '设备编号',
  name VARCHAR(100) NOT NULL COMMENT '设备名称',
  type VARCHAR(50) COMMENT '设备类型',
  model VARCHAR(100) COMMENT '设备型号',
  alarm VARCHAR(100) COMMENT '当前告警',
  location VARCHAR(100) COMMENT '安装位置',
  power DOUBLE COMMENT '功率',
  flow DOUBLE COMMENT '流量',
  status VARCHAR(20) COMMENT '设备状态: 在线, 离线, 未知'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='设备表';

INSERT INTO device (code, name, type, model, alarm, location, power, flow, status) VALUES
('DC-001', '1#风机设备', '风机', 'ZETA-000001', '警告(6)·严重(2)', 'XXX智慧工厂', 45.5, 120.0, '在线'),
('DC-002', '2#压缩机', '压缩机', 'ZETA-000002', '', 'XXX智慧工厂', 78.3, 200.0, '离线'),
('DC-003', '3#泵站', '泵机', 'ZETA-000003', '', 'XXX智慧工厂', 44.3, 130.0, '未知'),
('DC-004', '4#冷却塔', '冷却塔', 'CT-2023X', '警告(1)', 'XXX智慧工厂', 12.5, 80.0, '在线'),
('DC-005', '5#发电机', '发电机', 'GEN-500', '', '备用电源间', 0.0, 0.0, '离线'),
('DC-006', '6#空调机组', '空调', 'AC-100', '', '办公楼顶层', 22.1, 500.0, '在线'),
('DC-007', '7#排污泵', '泵机', 'PUMP-X1', '严重(1)', '污水处理站', 15.0, 50.0, '在线'),
('DC-008', '8#传送带电机', '电机', 'M-200', '', '流水线A', 5.5, 0.0, '在线'),
('DC-009', '9#锅炉', '锅炉', 'BL-800', '', '动力车间', 100.2, 50.0, '离线'),
('DC-010', '10#监控主机', '服务器', 'SRV-PRO', '', '中控室', 0.8, 0.0, '在线');

DROP TABLE IF EXISTS sys_user;
CREATE TABLE sys_user (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_name VARCHAR(50) NOT NULL COMMENT '用户名称',
  login_name VARCHAR(50) NOT NULL COMMENT '登录名',
  password VARCHAR(100) NOT NULL COMMENT '密码',
  email VARCHAR(100) COMMENT '电子邮箱',
  mobile VARCHAR(20) COMMENT '手机',
  status INT DEFAULT 1 COMMENT '状态: 0禁用, 1启用',
  project VARCHAR(100) COMMENT '所属项目'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户表';

INSERT INTO sys_user (user_name, login_name, password, email, mobile, status, project) VALUES
('管理员', 'admin', '123', 'admin@chaowei.com', '13800138000', 1, '超微设备智能运维平台'),
('张三', 'zhangsan', '123', 'zhangsan@chaowei.com', '13900139000', 1, '测试项目A'),
('李四', 'lisi', '123', 'lisi@chaowei.com', '13700137000', 0, '测试项目B');

DROP TABLE IF EXISTS sys_project;
CREATE TABLE sys_project (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL COMMENT '项目名称',
  code VARCHAR(50) COMMENT '项目代码',
  location VARCHAR(100) COMMENT '项目位置',
  image_url VARCHAR(255) COMMENT '项目封面图',
  status VARCHAR(20) DEFAULT '正常' COMMENT '状态'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='项目表';

INSERT INTO sys_project (name, code, location, status) VALUES 
('厦门软三项目', 'FJ-XM-001', '中国/福建/厦门', '正常'),
('北京亦庄数据中心', 'BJ-YZ-002', '中国/北京', '正常'),
('上海张江园区', 'SH-ZJ-003', '中国/上海', '维保期'),
('深圳南山科技园', 'GD-SZ-004', '中国/广东/深圳', '正常');
