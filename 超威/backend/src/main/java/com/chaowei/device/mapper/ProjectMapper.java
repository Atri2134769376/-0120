package com.chaowei.device.mapper;

import com.chaowei.device.entity.Project;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Select;

import java.util.List;

@Mapper
public interface ProjectMapper {
    @Select("SELECT * FROM sys_project")
    List<Project> findAll();

    @Select("SELECT * FROM sys_project WHERE id = #{id}")
    Project findById(Long id);
}
