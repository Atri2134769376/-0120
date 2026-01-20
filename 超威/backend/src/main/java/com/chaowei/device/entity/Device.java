package com.chaowei.device.entity;

import lombok.Data;

@Data
public class Device {
    private Long id;
    private String code;
    private String name;
    private String type;
    private String model;
    private String alarm; // "警告(6)·严重(2)"
    private String location;
    private Double power;
    private Double flow;
    private String status; // "online", "offline", "unknown"
}
