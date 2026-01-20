package com.chaowei.device.controller;

import com.chaowei.device.entity.User;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@RestController
@RequestMapping("/api/users")
@CrossOrigin(origins = "*")
public class UserController {

    @PostMapping("/login")
    public org.springframework.http.ResponseEntity<?> login(@RequestBody User loginUser) {
        List<User> users = list();
        for (User u : users) {
            if (u.getLoginName().equals(loginUser.getLoginName()) && u.getPassword().equals(loginUser.getPassword())) {
                return org.springframework.http.ResponseEntity.ok(u);
            }
        }
        return org.springframework.http.ResponseEntity.status(401).body("用户名或密码错误");
    }

    @GetMapping
    public List<User> list() {
        // Mock data
        List<User> list = new ArrayList<>();
        list.add(createUser(1L, "管理员", "admin", "123", "admin@chaowei.com", "13800138000", 1, "超微设备智能运维平台"));
        list.add(createUser(2L, "张三", "zhangsan", "123", "zhangsan@chaowei.com", "13900139000", 1, "测试项目A"));
        list.add(createUser(3L, "李四", "lisi", "123", "lisi@chaowei.com", "13700137000", 0, "测试项目B"));
        return list;
    }

    private User createUser(Long id, String userName, String loginName, String password, String email, String mobile, Integer status, String project) {
        User u = new User();
        u.setId(id);
        u.setUserName(userName);
        u.setLoginName(loginName);
        u.setPassword(password);
        u.setEmail(email);
        u.setMobile(mobile);
        u.setStatus(status);
        u.setProject(project);
        return u;
    }
}
