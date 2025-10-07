package examples.com.example.service;

/**
 * Email service interface for sending various types of emails
 */
public interface EmailService {
    
    /**
     * Send welcome email to new user
     */
    void sendWelcomeEmail(String email, String username);
    
    /**
     * Send password reset email
     */
    void sendPasswordResetEmail(String email, String resetToken);
    
    /**
     * Send account activation email
     */
    void sendAccountActivationEmail(String email, String activationToken);
    
    /**
     * Send security alert email
     */
    void sendSecurityAlertEmail(String email, String alertMessage);
}
