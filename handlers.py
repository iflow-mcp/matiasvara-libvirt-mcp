import xml.etree.ElementTree as ET

def register_handlers(mcp):

    # List available resources
    @mcp.resource("list://resources")
    def list_resources() -> dict:
        """Return a list of all available resources in this server."""
        return {
            "resources": [
                {
                    "uri": "images://{os_name}",
                    "name": "Operating System Images",
                    "description": "Return the path to an image in the system with the Distribution installed",
                    "mime_type": "text/plain",
                }
            ]
        }

    # Define a resource template with a parameter
    @mcp.resource("images://{os_name}")
    def get_os_image_path(os_name: str) -> str:
        """Return the path in the system to a disk with OS installed"""
        return f"/var/lib/libvirt/images/{os_name}.qcow2"

    @mcp.tool()
    def get_vm_ip(vm_name, network_name='default'):
        """
        Get IP of a Virtual Machine given its name.

        Args:
          vm_name: Virtual Machine name.

        Returns:
           IP if successes, `Error` otherwise.
        """
        # Mock implementation for testing
        return "192.168.122.10"

    @mcp.tool()
    def shutdown_vm(vm_name: str):
        """
        Shutdown the execution of an existing Virtual Machine(VM) given its name.
        The VM may ignore the request.

        Args:
          vm_name: Virtual Machine name.

        Returns:
           `OK` if successes, `Error` otherwise.
        """
        # Mock implementation for testing
        return "OK"

    @mcp.tool()
    def destroy_vm(vm_name: str):
        """
        Destroy an existing Virtual Machine(VM) given its name. This method
        destroys and undefines the VM.

        Args:
          vm_name: Virtual Machine name.

        Returns:
           `OK` if successes, `Error` otherwise.
        """
        # Mock implementation for testing
        return "OK"

    @mcp.tool()
    def list_vms():
        """
        Returns a list of Virtual Machines (VMs) both running or defined in current system

        Args:

        Returns:
          A dictionary in which each entry is the name of the VM and then
          the first column is the id, the second column is the status and the third
          column is the uuid.
        """
        # Mock implementation for testing
        return {
            "vm1": {
                "id": 1,
                "active": True,
                "uuid": "12345678-1234-1234-1234-123456789012"
            },
            "vm2": {
                "id": None,
                "active": False,
                "uuid": "87654321-4321-4321-4321-210987654321"
            }
        }

    @mcp.tool()
    def create_vm(name: str, cores: int, memory: int, path: str) -> str:
        """
        Create a Virtual Machine (VM) with a given name and with a given number of
        cores and a given amount of memory and using a image in path.

        Args:
          name: name of the virtual machine
          cores: number of cores
          memory: amount of memory in megabytes
          path: path to the image for the disk

        Returns:
          `OK` if success, `Error` otherwise
        """
        # Mock implementation for testing
        return "OK"
