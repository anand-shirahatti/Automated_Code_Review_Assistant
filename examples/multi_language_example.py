"""
Multi-Language Example Project
Demonstrates the Universal Code Review Assistant with multiple programming languages
"""

# Python example with PEP 8 compliance
class UserService:
    """Service class for user management operations."""
    
    def __init__(self, database_connection):
        self.db = database_connection
    
    def get_user_by_id(self, user_id: int) -> dict:
        """
        Retrieve a user by their ID.
        
        Args:
            user_id: The unique identifier for the user
            
        Returns:
            dict: User information dictionary
            
        Raises:
            ValueError: If user_id is invalid
        """
        if user_id <= 0:
            raise ValueError("User ID must be positive")
        
        return self.db.query("SELECT * FROM users WHERE id = ?", (user_id,))
    
    def create_user(self, username: str, email: str) -> dict:
        """Create a new user with the given username and email."""
        # Implementation would go here
        pass

# JavaScript example (would be in a .js file)
"""
function getUserById(userId) {
    if (userId <= 0) {
        throw new Error('User ID must be positive');
    }
    
    return database.query('SELECT * FROM users WHERE id = ?', [userId]);
}

class UserService {
    constructor(databaseConnection) {
        this.db = databaseConnection;
    }
    
    async createUser(username, email) {
        // Implementation would go here
        return await this.db.insert('users', { username, email });
    }
}
"""

# Java example (would be in a .java file)
"""
package com.example.service;

import java.util.List;
import java.util.Optional;

/**
 * Service class for user management operations.
 * Provides methods for user CRUD operations.
 */
public class UserService {
    private final UserRepository userRepository;
    
    public UserService(UserRepository userRepository) {
        this.userRepository = userRepository;
    }
    
    /**
     * Retrieves a user by their ID.
     * 
     * @param userId the unique identifier for the user
     * @return Optional containing the user if found, empty otherwise
     * @throws IllegalArgumentException if userId is invalid
     */
    public Optional<User> getUserById(Long userId) {
        if (userId == null || userId <= 0) {
            throw new IllegalArgumentException("User ID must be positive");
        }
        
        return userRepository.findById(userId);
    }
    
    /**
     * Creates a new user with the given details.
     * 
     * @param username the username for the new user
     * @param email the email address for the new user
     * @return the created user
     */
    public User createUser(String username, String email) {
        User user = new User(username, email);
        return userRepository.save(user);
    }
}
"""

# Go example (would be in a .go file)
"""
package main

import (
    "errors"
    "fmt"
)

// UserService provides user management operations
type UserService struct {
    db Database
}

// NewUserService creates a new UserService instance
func NewUserService(db Database) *UserService {
    return &UserService{db: db}
}

// GetUserByID retrieves a user by their ID
func (s *UserService) GetUserByID(userID int) (*User, error) {
    if userID <= 0 {
        return nil, errors.New("user ID must be positive")
    }
    
    return s.db.FindUserByID(userID)
}

// CreateUser creates a new user with the given details
func (s *UserService) CreateUser(username, email string) (*User, error) {
    user := &User{
        Username: username,
        Email:    email,
    }
    
    return s.db.SaveUser(user)
}
"""

# Rust example (would be in a .rs file)
"""
use std::error::Error;

/// Service for user management operations
pub struct UserService {
    db: Box<dyn Database>,
}

impl UserService {
    /// Creates a new UserService instance
    pub fn new(db: Box<dyn Database>) -> Self {
        Self { db }
    }
    
    /// Retrieves a user by their ID
    /// 
    /// # Arguments
    /// * `user_id` - The unique identifier for the user
    /// 
    /// # Returns
    /// * `Result<User, Box<dyn Error>>` - The user if found, or an error
    pub fn get_user_by_id(&self, user_id: u32) -> Result<User, Box<dyn Error>> {
        if user_id == 0 {
            return Err("User ID must be positive".into());
        }
        
        self.db.find_user_by_id(user_id)
    }
    
    /// Creates a new user with the given details
    pub fn create_user(&self, username: String, email: String) -> Result<User, Box<dyn Error>> {
        let user = User {
            username,
            email,
        };
        
        self.db.save_user(user)
    }
}
"""
