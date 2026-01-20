package com.chaowei.device.entity;

import lombok.Data;

@Data
public class Project {
    private Long id;
    private String name;
    private String code;
    private String location;
    private String imageUrl;
    private String status;
}
