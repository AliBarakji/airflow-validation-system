using Microsoft.EntityFrameworkCore;
using WorkflowValidationAPI.Models;

namespace WorkflowValidationAPI.Data;

public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options) : base(options)
    {
    }

    public DbSet<ValidationResult> ValidationResults { get; set; }
}