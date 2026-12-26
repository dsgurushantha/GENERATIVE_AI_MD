from mcp.server.fastmcp import FastMCP

mcp = FastMCP("guru mcp")

@mcp.tool()
def calculate_total(quantity: int, price:float) -> float:
    """Calculate total price"""
    return quantity * price

@mcp.tool()
def get_answer(name: str) -> str:
    """Get Information of the Employee"""
    
    employee = {
        
        "guru": "SAP ML Engineer Specialist",
        "surya": "Devops Specialist",
        "subhajit":"Scrum Master"
    }
    
    return employee.get(
        name.lower(),
        "employee not found"
    )
    
@mcp.tool()    
def add_employee(name:str, designation:str) -> str:
    """Add a Employee to Demo"""
 
    return f"Employee:{name} has been added with designation {designation}"
 
if __name__ == "__main__":
    mcp.run()
      
    