package examples.com.example.repository;

import examples.com.example.model.User;
import java.util.List;
import java.util.Optional;

/**
 * User repository interface with custom queries
 * Simplified version without Spring dependencies for testing
 */
public interface UserRepository {
    
    /**
     * Find user by username
     */
    Optional<User> findByUsername(String username);
    
    /**
     * Find user by email
     */
    Optional<User> findByEmail(String email);
    
    /**
     * Find active users
     */
    List<User> findActiveUsers();
    
    /**
     * Find users created after specific date
     */
    List<User> findUsersCreatedAfter(java.time.LocalDateTime date);
    
    /**
     * Count users by active status
     */
    long countByActiveStatus(boolean active);
    
    /**
     * Find users with failed login attempts
     */
    List<User> findUsersWithFailedLogins(int threshold);
    
    /**
     * Save user
     */
    User save(User user);
    
    /**
     * Find user by ID
     */
    Optional<User> findById(Long id);
    
    /**
     * Find all users
     */
    List<User> findAll();
    
    /**
     * Delete user
     */
    void delete(User user);
}