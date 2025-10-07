package examples.com.example.service;

/**
 * Notification service interface for various user notifications
 */
public interface NotificationService {
    
    /**
     * Send login notification
     */
    void sendLoginNotification(String email, String ipAddress);
    
    /**
     * Send account activated notification
     */
    void sendAccountActivatedNotification(String email);
    
    /**
     * Send account deactivated notification
     */
    void sendAccountDeactivatedNotification(String email);
    
    /**
     * Send account deleted notification
     */
    void sendAccountDeletedNotification(String email);
    
    /**
     * Send security breach notification
     */
    void sendSecurityBreachNotification(String email, String details);
}
