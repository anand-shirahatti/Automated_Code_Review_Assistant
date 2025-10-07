package examples.com.example.dto;

/**
 * User statistics DTO for reporting user metrics
 */
public class UserStatistics {
    private int totalUsers;
    private int activeUsers;
    private int inactiveUsers;
    private int activeSessions;
    private double averageLoginAttempts;
    
    // Constructors
    public UserStatistics() {}
    
    public UserStatistics(int totalUsers, int activeUsers, int inactiveUsers, int activeSessions, double averageLoginAttempts) {
        this.totalUsers = totalUsers;
        this.activeUsers = activeUsers;
        this.inactiveUsers = inactiveUsers;
        this.activeSessions = activeSessions;
        this.averageLoginAttempts = averageLoginAttempts;
    }
    
    // Getters and setters
    public int getTotalUsers() { return totalUsers; }
    public void setTotalUsers(int totalUsers) { this.totalUsers = totalUsers; }
    
    public int getActiveUsers() { return activeUsers; }
    public void setActiveUsers(int activeUsers) { this.activeUsers = activeUsers; }
    
    public int getInactiveUsers() { return inactiveUsers; }
    public void setInactiveUsers(int inactiveUsers) { this.inactiveUsers = inactiveUsers; }
    
    public int getActiveSessions() { return activeSessions; }
    public void setActiveSessions(int activeSessions) { this.activeSessions = activeSessions; }
    
    public double getAverageLoginAttempts() { return averageLoginAttempts; }
    public void setAverageLoginAttempts(double averageLoginAttempts) { this.averageLoginAttempts = averageLoginAttempts; }
    
    @Override
    public String toString() {
        return "UserStatistics{" +
                "totalUsers=" + totalUsers +
                ", activeUsers=" + activeUsers +
                ", inactiveUsers=" + inactiveUsers +
                ", activeSessions=" + activeSessions +
                ", averageLoginAttempts=" + averageLoginAttempts +
                '}';
    }
}
