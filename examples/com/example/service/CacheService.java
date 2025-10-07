package examples.com.example.service;

/**
 * Cache service interface for managing cached data
 */
public interface CacheService {
    
    /**
     * Put object in cache
     */
    void put(String key, Object value);
    
    /**
     * Get object from cache
     */
    Object get(String key);
    
    /**
     * Remove object from cache
     */
    void remove(String key);
    
    /**
     * Clear all cache
     */
    void clear();
    
    /**
     * Check if key exists in cache
     */
    boolean contains(String key);
}
