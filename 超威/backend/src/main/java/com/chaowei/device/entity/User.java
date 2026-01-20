package com.chaowei.device.entity;

import lombok.Data;

@Data
public class User {
    private Long id;
    private String userName;
    private String loginName;
    private String password;
    private String email;
    private String mobile;
    private Integer status; // 0: Disabled, 1: Enabled
    private String project;
}
