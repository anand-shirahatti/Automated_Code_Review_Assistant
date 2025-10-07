package examples.com.example.dto;

import java.util.List;

/**
 * Generic search result DTO for paginated search operations
 */
public class SearchResult<T> {
    private List<T> data;
    private int totalCount;
    private int page;
    private int size;
    private int totalPages;
    
    // Constructors
    public SearchResult() {}
    
    public SearchResult(List<T> data, int totalCount, int page, int size) {
        this.data = data;
        this.totalCount = totalCount;
        this.page = page;
        this.size = size;
        this.totalPages = (int) Math.ceil((double) totalCount / size);
    }
    
    // Getters and setters
    public List<T> getData() { return data; }
    public void setData(List<T> data) { this.data = data; }
    
    public int getTotalCount() { return totalCount; }
    public void setTotalCount(int totalCount) { this.totalCount = totalCount; }
    
    public int getPage() { return page; }
    public void setPage(int page) { this.page = page; }
    
    public int getSize() { return size; }
    public void setSize(int size) { this.size = size; }
    
    public int getTotalPages() { return totalPages; }
    public void setTotalPages(int totalPages) { this.totalPages = totalPages; }
    
    @Override
    public String toString() {
        return "SearchResult{" +
                "data=" + (data != null ? data.size() : 0) + " items" +
                ", totalCount=" + totalCount +
                ", page=" + page +
                ", size=" + size +
                ", totalPages=" + totalPages +
                '}';
    }
}