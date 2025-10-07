package examples.com.example.service;

import examples.com.example.model.User;
import examples.com.example.repository.UserRepository;
import java.util.List;
import java.util.Optional;
import java.util.stream.Collectors;

/**
 * User Service for basic user operations
 * This class demonstrates simpler service patterns compared to ComplexUserManagementService
 */
public class UserService {
    
    private UserRepository userRepository;
    private EmailService emailService;
    
    // Constructor for dependency injection
    public UserService(UserRepository userRepository, EmailService emailService) {
        this.userRepository = userRepository;
        this.emailService = emailService;
    }
    
    /**
     * Create a new user with basic validation
     */
    public User createUser(String username, String email, String password) {
        if (username == null || username.isEmpty()) {
            throw new IllegalArgumentException("Username cannot be null or empty");
        }
        
        if (email == null || !email.contains("@")) {
            throw new IllegalArgumentException("Invalid email format");
        }
        
        if (password == null || password.length() < 8) {
            throw new IllegalArgumentException("Password must be at least 8 characters");
        }
        
        User user = new User();
        user.setUsername(username);
        user.setEmail(email);
        user.setPassword(hashPassword(password));
        user.setActive(true);
        
        User savedUser = userRepository.save(user);
        
        try {
            emailService.sendWelcomeEmail(savedUser.getEmail(), savedUser.getUsername());
        } catch (Exception e) {
            // Log error but don't fail user creation
            System.err.println("Failed to send welcome email: " + e.getMessage());
        }
        
        return savedUser;
    }
    
    /**
     * Get user by ID
     */
    public User getUserById(Long id) {
        if (id == null || id <= 0) {
            throw new IllegalArgumentException("Invalid user ID");
        }
        
        Optional<User> user = userRepository.findById(id);
        if (user.isPresent()) {
            return user.get();
        } else {
            throw new RuntimeException("User not found with ID: " + id);
        }
    }
    
    /**
     * Get all users
     */
    public List<User> getAllUsers() {
        return userRepository.findAll();
    }
    
    /**
     * Get only active users
     */
    public List<User> getActiveUsers() {
        return userRepository.findAll().stream()
            .filter(user -> user.isActive())
            .collect(Collectors.toList());
    }
    
    /**
     * Update user information
     */
    public User updateUser(Long id, String username, String email) {
        if (id == null || id <= 0) {
            throw new IllegalArgumentException("Invalid user ID");
        }
        
        User user = getUserById(id);
        
        if (username != null && !username.isEmpty()) {
            user.setUsername(username);
        }
        
        if (email != null && email.contains("@")) {
            user.setEmail(email);
        }
        
        return userRepository.save(user);
    }
    
    /**
     * Delete user by ID
     */
    public void deleteUser(Long id) {
        if (id == null || id <= 0) {
            throw new IllegalArgumentException("Invalid user ID");
        }
        
        User user = getUserById(id);
        userRepository.delete(user);
    }
    
    /**
     * Search users by query string
     */
    public List<User> searchUsers(String query) {
        if (query == null || query.trim().isEmpty()) {
            return getAllUsers();
        }
        
        String searchTerm = query.toLowerCase().trim();
        
        return userRepository.findAll().stream()
            .filter(user -> {
                boolean usernameMatch = user.getUsername().toLowerCase().contains(searchTerm);
                boolean emailMatch = user.getEmail().toLowerCase().contains(searchTerm);
                return usernameMatch || emailMatch;
            })
            .collect(Collectors.toList());
    }
    
    /**
     * Validate user credentials
     */
    public boolean validateUserCredentials(String username, String password) {
        if (username == null || password == null) {
            return false;
        }
        
        List<User> users = userRepository.findAll();
        for (User user : users) {
            if (user.getUsername().equals(username)) {
                if (user.getPassword().equals(hashPassword(password))) {
                    return true;
                }
            }
        }
        
        return false;
    }
    
    /**
     * Hash password using simple implementation
     * Note: In production, use BCrypt or similar secure hashing
     */
    private String hashPassword(String password) {
        // Simple hash implementation - in real app use BCrypt
        return String.valueOf(password.hashCode());
    }
}