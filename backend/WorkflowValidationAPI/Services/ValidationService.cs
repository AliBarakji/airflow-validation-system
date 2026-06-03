using WorkflowValidationAPI.Data;
using WorkflowValidationAPI.Models;

namespace WorkflowValidationAPI.Services;

public class ValidationService
{
    private readonly AppDbContext _context;

    public ValidationService(AppDbContext context)
    {
        _context = context;
    }

    public List<ValidationResult> GetAll()
    {
        return _context.ValidationResults.ToList();
    }

    public ValidationResult Add(ValidationResult result)
    {
        result.ValidatedAt = DateTime.Now;

        _context.ValidationResults.Add(result);
        _context.SaveChanges();

        return result;
    }
}