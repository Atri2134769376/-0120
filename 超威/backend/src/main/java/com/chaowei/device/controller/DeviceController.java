package com.chaowei.device.controller;

import com.chaowei.device.entity.Device;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/devices")
public class DeviceController {

    @GetMapping
    public List<Device> list() {
        // In a real application, this would come from a Service -> Mapper -> Database
        // For this demo, we return the mock data directly to ensure immediate availability.
        // You can switch to the database implementation by uncommenting the Service usage.
        
        List<Device> list = new ArrayList<>();
        
        list.add(createDevice(1L, "DC-001", "1#风机设备", "风机", "ZETA-000001", "警告(6)·严重(2)", "XXX智慧工厂", 45.5, 120.0, "在线"));
        list.add(createDevice(2L, "DC-002", "2#压缩机", "压缩机", "ZETA-000002", "", "XXX智慧工厂", 78.3, 200.0, "离线"));
        list.add(createDevice(3L, "DC-003", "3#泵站", "泵机", "ZETA-000003", "", "XXX智慧工厂", 44.3, 130.0, "未知"));
        list.add(createDevice(4L, "DC-004", "4#冷却塔", "冷却塔", "CT-2023X", "警告(1)", "XXX智慧工厂", 12.5, 80.0, "在线"));
        list.add(createDevice(5L, "DC-005", "5#发电机", "发电机", "GEN-500", "", "备用电源间", 0.0, 0.0, "离线"));
        list.add(createDevice(6L, "DC-006", "6#空调机组", "空调", "AC-100", "", "办公楼顶层", 22.1, 500.0, "在线"));
        list.add(createDevice(7L, "DC-007", "7#排污泵", "泵机", "PUMP-X1", "严重(1)", "污水处理站", 15.0, 50.0, "在线"));
        list.add(createDevice(8L, "DC-008", "8#传送带电机", "电机", "M-200", "", "流水线A", 5.5, 0.0, "在线"));
        list.add(createDevice(9L, "DC-009", "9#锅炉", "锅炉", "BL-800", "", "动力车间", 100.2, 50.0, "离线"));
        list.add(createDevice(10L, "DC-010", "10#监控主机", "服务器", "SRV-PRO", "", "中控室", 0.8, 0.0, "在线"));
        
        return list;
    }

    private Device createDevice(Long id, String code, String name, String type, String model, String alarm, String location, Double power, Double flow, String status) {
        Device d = new Device();
        d.setId(id);
        d.setCode(code);
        d.setName(name);
        d.setType(type);
        d.setModel(model);
        d.setAlarm(alarm);
        d.setLocation(location);
        d.setPower(power);
        d.setFlow(flow);
        d.setStatus(status);
        return d;
    }
}
