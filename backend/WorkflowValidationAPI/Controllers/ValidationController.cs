using Microsoft.AspNetCore.Mvc;
using WorkflowValidationAPI.Models;
using WorkflowValidationAPI.Services;

namespace WorkflowValidationAPI.Controllers;

[ApiController]
[Route("api/[controller]")]
public class ValidationController : ControllerBase
{
    private readonly ValidationService _validationService;

    public ValidationController(ValidationService validationService)
    {
        _validationService = validationService;
    }

    [HttpGet]
    public IActionResult GetResults()
    {
        return Ok(_validationService.GetAll());
    }

    [HttpPost]
    public IActionResult AddResult(ValidationResult result)
    {
        var createdResult = _validationService.Add(result);

        return Created("", createdResult);
    }
}