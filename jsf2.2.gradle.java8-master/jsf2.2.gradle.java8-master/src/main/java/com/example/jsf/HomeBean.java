package com.example.jsf;

import java.io.Serializable;

import jakarta.enterprise.context.RequestScoped;
import jakarta.inject.Named;

@Named("homeBean")
@RequestScoped
public class HomeBean implements Serializable {

    private static final long serialVersionUID = 1L;
    
    private String dashboardMessage = "Welcome to the Application Dashboard!";
    
    public String getDashboardMessage() {
        return dashboardMessage;
    }

    public void setDashboardMessage(String dashboardMessage) {
        this.dashboardMessage = dashboardMessage;
    }
}
