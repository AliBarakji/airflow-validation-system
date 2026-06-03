namespace WorkflowValidationAPI.Models;

public class ValidationResult
{
    public int Id { get; set; }

    public string WorkflowName { get; set; } = string.Empty;

    public string Status { get; set; } = string.Empty;

    public string Message { get; set; } = string.Empty;

    public DateTime ValidatedAt { get; set; }
}