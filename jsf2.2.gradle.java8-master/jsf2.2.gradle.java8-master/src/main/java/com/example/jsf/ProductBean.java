package com.example.jsf;

import java.io.Serializable;
import java.util.ArrayList;
import java.util.List;

import jakarta.enterprise.context.RequestScoped;
import jakarta.inject.Named;

@Named("productBean")
@RequestScoped
public class ProductBean implements Serializable {

    private static final long serialVersionUID = 1L;
    
    private List<Product> products;

    public ProductBean() {
        products = new ArrayList<>();
        products.add(new Product("P101", "Laptop Pro", "Electronics", 1299.99));
        products.add(new Product("P102", "Wireless Mouse", "Electronics", 29.99));
        products.add(new Product("P103", "Office Chair", "Furniture", 199.50));
        products.add(new Product("P104", "Desk Lamp", "Furniture", 45.00));
        products.add(new Product("P105", "Coffee Mug", "Accessories", 12.99));
    }

    public List<Product> getProducts() {
        return products;
    }
}
