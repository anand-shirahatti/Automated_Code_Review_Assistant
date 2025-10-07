package examples.com.example.service;

import java.util.Map;

/**
 * Audit service interface for logging user activities
 */
public interface AuditService {
    
    /**
     * Log user creation
     */
    void logUserCreation(Long userId, String username, String email);
    
    /**
     * Log user login
     */
    void logUserLogin(Long userId, String ipAddress, String sessionId);
    
    /**
     * Log user update
     */
    void logUserUpdate(Long userId, Map<String, Object> changes, String updatedBy, String reason);
    
    /**
     * Log user deletion
     */
    void logUserDeletion(Long userId, String username, String deletedBy, String reason);
    
    /**
     * Log security event
     */
    void logSecurityEvent(String eventType, Long userId, String details);
}
