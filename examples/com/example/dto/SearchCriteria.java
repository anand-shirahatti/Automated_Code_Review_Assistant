package examples.com.example.dto;

import java.time.LocalDateTime;
import java.util.Map;

/**
 * Search criteria DTO for user search operations
 */
public class SearchCriteria {
    private String username;
    private String email;
    private Boolean activeOnly;
    private LocalDateTime createdAfter;
    private LocalDateTime createdBefore;
    private Map<String, Object> metadataFilters;
    
    // Constructors
    public SearchCriteria() {}
    
    public SearchCriteria(String username, String email, Boolean activeOnly) {
        this.username = username;
        this.email = email;
        this.activeOnly = activeOnly;
    }
    
    // Getters and setters
    public String getUsername() { return username; }
    public void setUsername(String username) { this.username = username; }
    
    public String getEmail() { return email; }
    public void setEmail(String email) { this.email = email; }
    
    public Boolean getActiveOnly() { return activeOnly; }
    public void setActiveOnly(Boolean activeOnly) { this.activeOnly = activeOnly; }
    
    public LocalDateTime getCreatedAfter() { return createdAfter; }
    public void setCreatedAfter(LocalDateTime createdAfter) { this.createdAfter = createdAfter; }
    
    public LocalDateTime getCreatedBefore() { return createdBefore; }
    public void setCreatedBefore(LocalDateTime createdBefore) { this.createdBefore = createdBefore; }
    
    public Map<String, Object> getMetadataFilters() { return metadataFilters; }
    public void setMetadataFilters(Map<String, Object> metadataFilters) { this.metadataFilters = metadataFilters; }
    
    @Override
    public String toString() {
        return "SearchCriteria{" +
                "username='" + username + '\'' +
                ", email='" + email + '\'' +
                ", activeOnly=" + activeOnly +
                ", createdAfter=" + createdAfter +
                ", createdBefore=" + createdBefore +
                '}';
    }
}
