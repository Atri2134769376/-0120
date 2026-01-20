package com.chaowei.device.service;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Service;

@Service
public class EmailService {

    @Autowired
    private JavaMailSender mailSender;

    @Value("${spring.mail.username}")
    private String fromEmail;

    /**
     * 发送测试邮件以验证邮箱可达性
     *
     * @param to 接收方邮件地址
     * @return boolean 发送成功返回true，失败返回false
     */
    public boolean checkEmailReachability(String to) {
        try {
            SimpleMailMessage message = new SimpleMailMessage();
            message.setFrom(fromEmail); 
            message.setTo(to);
            message.setSubject("邮箱可达性测试");
            message.setText("这是一封测试邮件，用于验证您的邮箱是否可正常接收邮件。");

            mailSender.send(message);
            return true;
        } catch (Exception e) {
            e.printStackTrace();
            return false;
        }
    }
}
