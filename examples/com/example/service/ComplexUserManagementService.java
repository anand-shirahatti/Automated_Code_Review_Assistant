package examples.com.example.service;

import examples.com.example.model.User;
import examples.com.example.repository.UserRepository;
import examples.com.example.dto.*;
import java.util.*;
import java.util.stream.Collectors;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.atomic.AtomicLong;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

/**
 * Complex User Management Service with multiple responsibilities
 * This class demonstrates various code quality issues for testing
 */
public class ComplexUserManagementService {
    
    private UserRepository userRepository;
    private EmailService emailService;
    private NotificationService notificationService;
    private AuditService auditService;
    private CacheService cacheService;
    
    private final Map<String, UserSession> activeSessions = new ConcurrentHashMap<>();
    private final AtomicLong sessionCounter = new AtomicLong(0);
    private static final int MAX_LOGIN_ATTEMPTS = 5;
    private static final long SESSION_TIMEOUT = 30 * 60 * 1000; // 30 minutes
    
    // Constructor for dependency injection
    public ComplexUserManagementService(UserRepository userRepository, 
                                      EmailService emailService,
                                      NotificationService notificationService,
                                      AuditService auditService,
                                      CacheService cacheService) {
        this.userRepository = userRepository;
        this.emailService = emailService;
        this.notificationService = notificationService;
        this.auditService = auditService;
        this.cacheService = cacheService;
    }
    
    /**
     * Creates a new user with complex validation and processing
     */
    public User createUser(String username, String email, String password, Map<String, Object> metadata) {
        // Complex validation logic
        if (username == null || username.trim().isEmpty()) {
            throw new IllegalArgumentException("Username cannot be null or empty");
        }
        
        if (email == null || !email.contains("@") || email.length() < 5) {
            throw new IllegalArgumentException("Invalid email format");
        }
        
        if (password == null || password.length() < 8) {
            throw new IllegalArgumentException("Password must be at least 8 characters");
        }
        
        // Check for existing user
        Optional<User> existingUser = userRepository.findByUsername(username);
        if (existingUser.isPresent()) {
            throw new RuntimeException("User already exists with username: " + username);
        }
        
        // Complex user creation with multiple steps
        User user = new User();
        user.setUsername(username);
        user.setEmail(email);
        user.setPassword(hashPassword(password));
        user.setActive(true);
        user.setCreatedAt(LocalDateTime.now());
        user.setLastLogin(null);
        user.setLoginAttempts(0);
        user.setMetadata(metadata);
        
        // Save user
        User savedUser = userRepository.save(user);
        
        // Send welcome email
        try {
            emailService.sendWelcomeEmail(savedUser.getEmail(), savedUser.getUsername());
        } catch (Exception e) {
            System.err.println("Failed to send welcome email: " + e.getMessage());
        }
        
        // Create audit log
        auditService.logUserCreation(savedUser.getId(), username, email);
        
        // Cache user data
        cacheService.put("user:" + savedUser.getId(), savedUser);
        
        return savedUser;
    }
    
    /**
     * Complex user authentication with session management
     */
    public UserSession authenticateUser(String username, String password, String ipAddress, Map<String, String> headers) {
        if (username == null || password == null) {
            throw new IllegalArgumentException("Username and password are required");
        }
        
        // Get user from database
        Optional<User> userOpt = userRepository.findByUsername(username);
        if (!userOpt.isPresent()) {
            throw new RuntimeException("User not found: " + username);
        }
        
        User user = userOpt.get();
        
        // Check if user is active
        if (!user.isActive()) {
            throw new RuntimeException("User account is deactivated");
        }
        
        // Check login attempts
        if (user.getLoginAttempts() >= MAX_LOGIN_ATTEMPTS) {
            throw new RuntimeException("Account locked due to too many failed attempts");
        }
        
        // Verify password
        String hashedPassword = hashPassword(password);
        if (!user.getPassword().equals(hashedPassword)) {
            // Increment login attempts
            user.setLoginAttempts(user.getLoginAttempts() + 1);
            userRepository.save(user);
            throw new RuntimeException("Invalid credentials");
        }
        
        // Reset login attempts on successful login
        user.setLoginAttempts(0);
        user.setLastLogin(LocalDateTime.now());
        userRepository.save(user);
        
        // Create session
        String sessionId = generateSessionId();
        UserSession session = new UserSession();
        session.setId(sessionId);
        session.setUserId(user.getId());
        session.setUsername(user.getUsername());
        session.setIpAddress(ipAddress);
        session.setCreatedAt(LocalDateTime.now());
        session.setExpiresAt(LocalDateTime.now().plusMinutes(30));
        session.setHeaders(headers);
        
        // Store session
        activeSessions.put(sessionId, session);
        
        // Send login notification
        try {
            notificationService.sendLoginNotification(user.getEmail(), ipAddress);
        } catch (Exception e) {
            System.err.println("Failed to send login notification: " + e.getMessage());
        }
        
        // Audit login
        auditService.logUserLogin(user.getId(), ipAddress, sessionId);
        
        return session;
    }
    
    /**
     * Complex user search with multiple criteria and pagination
     */
    public SearchResult<User> searchUsers(SearchCriteria criteria, int page, int size, String sortBy, String sortDirection) {
        if (criteria == null) {
            criteria = new SearchCriteria();
        }
        
        List<User> allUsers = userRepository.findAll();
        List<User> filteredUsers = new ArrayList<>();
        
        // Complex filtering logic
        for (User user : allUsers) {
            boolean matches = true;
            
            // Username filter
            if (criteria.getUsername() != null && !criteria.getUsername().isEmpty()) {
                if (!user.getUsername().toLowerCase().contains(criteria.getUsername().toLowerCase())) {
                    matches = false;
                }
            }
            
            // Email filter
            if (criteria.getEmail() != null && !criteria.getEmail().isEmpty()) {
                if (!user.getEmail().toLowerCase().contains(criteria.getEmail().toLowerCase())) {
                    matches = false;
                }
            }
            
            // Active status filter
            if (criteria.getActiveOnly() != null) {
                if (criteria.getActiveOnly() && !user.isActive()) {
                    matches = false;
                }
            }
            
            // Date range filter
            if (criteria.getCreatedAfter() != null) {
                if (user.getCreatedAt().isBefore(criteria.getCreatedAfter())) {
                    matches = false;
                }
            }
            
            if (criteria.getCreatedBefore() != null) {
                if (user.getCreatedAt().isAfter(criteria.getCreatedBefore())) {
                    matches = false;
                }
            }
            
            // Metadata filter
            if (criteria.getMetadataFilters() != null && !criteria.getMetadataFilters().isEmpty()) {
                for (Map.Entry<String, Object> entry : criteria.getMetadataFilters().entrySet()) {
                    if (user.getMetadata() == null || !user.getMetadata().containsKey(entry.getKey())) {
                        matches = false;
                        break;
                    }
                    if (!user.getMetadata().get(entry.getKey()).equals(entry.getValue())) {
                        matches = false;
                        break;
                    }
                }
            }
            
            if (matches) {
                filteredUsers.add(user);
            }
        }
        
        // Sorting
        if (sortBy != null && !sortBy.isEmpty()) {
            filteredUsers.sort((u1, u2) -> {
                int result = 0;
                switch (sortBy.toLowerCase()) {
                    case "username":
                        result = u1.getUsername().compareTo(u2.getUsername());
                        break;
                    case "email":
                        result = u1.getEmail().compareTo(u2.getEmail());
                        break;
                    case "createdat":
                        result = u1.getCreatedAt().compareTo(u2.getCreatedAt());
                        break;
                    default:
                        result = 0;
                }
                return "desc".equalsIgnoreCase(sortDirection) ? -result : result;
            });
        }
        
        // Pagination
        int startIndex = page * size;
        int endIndex = Math.min(startIndex + size, filteredUsers.size());
        List<User> pageUsers = filteredUsers.subList(startIndex, endIndex);
        
        // Create result
        SearchResult<User> result = new SearchResult<>();
        result.setData(pageUsers);
        result.setTotalCount(filteredUsers.size());
        result.setPage(page);
        result.setSize(size);
        result.setTotalPages((int) Math.ceil((double) filteredUsers.size() / size));
        
        return result;
    }
    
    /**
     * Complex user update with validation and side effects
     */
    public User updateUser(Long userId, Map<String, Object> updates, String updatedBy, String reason) {
        if (userId == null || userId <= 0) {
            throw new IllegalArgumentException("Invalid user ID");
        }
        
        Optional<User> userOpt = userRepository.findById(userId);
        if (!userOpt.isPresent()) {
            throw new RuntimeException("User not found with ID: " + userId);
        }
        
        User user = userOpt.get();
        boolean changesMade = false;
        
        // Update username
        if (updates.containsKey("username")) {
            String newUsername = (String) updates.get("username");
            if (newUsername != null && !newUsername.equals(user.getUsername())) {
                // Check if username is already taken
                Optional<User> existingUser = userRepository.findByUsername(newUsername);
                if (existingUser.isPresent() && !existingUser.get().getId().equals(userId)) {
                    throw new RuntimeException("Username already taken: " + newUsername);
                }
                user.setUsername(newUsername);
                changesMade = true;
            }
        }
        
        // Update email
        if (updates.containsKey("email")) {
            String newEmail = (String) updates.get("email");
            if (newEmail != null && !newEmail.equals(user.getEmail())) {
                if (!newEmail.contains("@")) {
                    throw new IllegalArgumentException("Invalid email format");
                }
                user.setEmail(newEmail);
                changesMade = true;
            }
        }
        
        // Update password
        if (updates.containsKey("password")) {
            String newPassword = (String) updates.get("password");
            if (newPassword != null && newPassword.length() >= 8) {
                user.setPassword(hashPassword(newPassword));
                changesMade = true;
            }
        }
        
        // Update active status
        if (updates.containsKey("active")) {
            Boolean newActive = (Boolean) updates.get("active");
            if (newActive != null && newActive != user.isActive()) {
                user.setActive(newActive);
                changesMade = true;
                
                // Send notification
                try {
                    if (newActive) {
                        notificationService.sendAccountActivatedNotification(user.getEmail());
                    } else {
                        notificationService.sendAccountDeactivatedNotification(user.getEmail());
                    }
                } catch (Exception e) {
                    System.err.println("Failed to send status notification: " + e.getMessage());
                }
            }
        }
        
        // Update metadata
        if (updates.containsKey("metadata")) {
            @SuppressWarnings("unchecked")
            Map<String, Object> newMetadata = (Map<String, Object>) updates.get("metadata");
            if (newMetadata != null) {
                user.setMetadata(newMetadata);
                changesMade = true;
            }
        }
        
        if (changesMade) {
            user.setUpdatedAt(LocalDateTime.now());
            User savedUser = userRepository.save(user);
            
            // Update cache
            cacheService.put("user:" + savedUser.getId(), savedUser);
            
            // Audit the changes
            auditService.logUserUpdate(userId, updates, updatedBy, reason);
            
            return savedUser;
        }
        
        return user;
    }
    
    /**
     * Complex user deletion with cleanup
     */
    public void deleteUser(Long userId, String deletedBy, String reason) {
        if (userId == null || userId <= 0) {
            throw new IllegalArgumentException("Invalid user ID");
        }
        
        Optional<User> userOpt = userRepository.findById(userId);
        if (!userOpt.isPresent()) {
            throw new RuntimeException("User not found with ID: " + userId);
        }
        
        User user = userOpt.get();
        
        // Remove from active sessions
        activeSessions.entrySet().removeIf(entry -> entry.getValue().getUserId().equals(userId));
        
        // Clear from cache
        cacheService.remove("user:" + userId);
        
        // Delete user
        userRepository.delete(user);
        
        // Audit deletion
        auditService.logUserDeletion(userId, user.getUsername(), deletedBy, reason);
        
        // Send deletion notification
        try {
            notificationService.sendAccountDeletedNotification(user.getEmail());
        } catch (Exception e) {
            System.err.println("Failed to send deletion notification: " + e.getMessage());
        }
    }
    
    /**
     * Complex session management
     */
    public void cleanupExpiredSessions() {
        LocalDateTime now = LocalDateTime.now();
        List<String> expiredSessions = new ArrayList<>();
        
        for (Map.Entry<String, UserSession> entry : activeSessions.entrySet()) {
            if (entry.getValue().getExpiresAt().isBefore(now)) {
                expiredSessions.add(entry.getKey());
            }
        }
        
        for (String sessionId : expiredSessions) {
            activeSessions.remove(sessionId);
        }
    }
    
    /**
     * Get user statistics
     */
    public UserStatistics getUserStatistics() {
        List<User> allUsers = userRepository.findAll();
        
        UserStatistics stats = new UserStatistics();
        stats.setTotalUsers(allUsers.size());
        stats.setActiveUsers((int) allUsers.stream().filter(User::isActive).count());
        stats.setInactiveUsers((int) allUsers.stream().filter(u -> !u.isActive()).count());
        stats.setActiveSessions(activeSessions.size());
        
        // Calculate average login attempts
        double avgLoginAttempts = allUsers.stream()
            .mapToInt(User::getLoginAttempts)
            .average()
            .orElse(0.0);
        stats.setAverageLoginAttempts(avgLoginAttempts);
        
        return stats;
    }
    
    // Helper methods
    private String hashPassword(String password) {
        // Simple hash implementation - in real app use BCrypt
        return String.valueOf(password.hashCode());
    }
    
    private String generateSessionId() {
        return "session_" + sessionCounter.incrementAndGet() + "_" + System.currentTimeMillis();
    }
}