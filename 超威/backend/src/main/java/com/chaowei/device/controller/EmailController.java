package com.chaowei.device.controller;

import com.chaowei.device.service.EmailService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/email")
public class EmailController {

    @Autowired
    private EmailService emailService;

    @GetMapping("/check")
    public String checkEmail(@RequestParam String email) {
        boolean isReachable = emailService.checkEmailReachability(email);
        if (isReachable) {
            return "邮箱 " + email + " 可达，测试邮件已发送成功。";
        } else {
            return "邮箱 " + email + " 不可达或发送失败。";
        }
    }
}
