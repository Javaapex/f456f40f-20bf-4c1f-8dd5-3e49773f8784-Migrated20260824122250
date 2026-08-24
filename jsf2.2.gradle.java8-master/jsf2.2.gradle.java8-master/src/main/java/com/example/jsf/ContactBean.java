package com.example.jsf;

import java.io.Serializable;

import jakarta.enterprise.context.RequestScoped;
import jakarta.inject.Named;

@Named("contactBean")
@RequestScoped
public class ContactBean implements Serializable {

    private static final long serialVersionUID = 1L;
    
    private String name;
    private String email;
    private String subject;
    private String message;
    private String statusMessage;

    public String submit() {
        statusMessage = "Thank you, " + name + ". Your message about '" + subject + "' has been sent.";
        return "contact";
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getEmail() {
        return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }

    public String getSubject() {
        return subject;
    }

    public void setSubject(String subject) {
        this.subject = subject;
    }

    public String getMessage() {
        return message;
    }

    public void setMessage(String message) {
        this.message = message;
    }

    public String getStatusMessage() {
        return statusMessage;
    }
}
