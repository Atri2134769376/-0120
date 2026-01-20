package com.chaowei.device.controller;

import com.chaowei.device.entity.Project;
import com.chaowei.device.mapper.ProjectMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/projects")
@CrossOrigin(origins = "*")
public class ProjectController {

    @Autowired
    private ProjectMapper projectMapper;

    @GetMapping
    public List<Project> list() {
        return projectMapper.findAll();
    }
    
    // In a real app, this would filter by userId. 
    // For now, we return all projects as per requirement simplification.
    @GetMapping("/user/{userId}")
    public List<Project> listByUserId(@PathVariable Long userId) {
        return projectMapper.findAll();
    }
}
