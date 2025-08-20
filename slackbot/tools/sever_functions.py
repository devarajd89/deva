from agents import function_tool
import random
import paramiko
import os
import glob
from typing import Optional, List

@function_tool
def execute_command_in_server(server_name_or_ip: str, command: str) -> str:
    """
    This function will execute given commands in the server using ssh.
    
    Args:
        server_name_or_ip: The hostname or IP address of the server
        command: The command to execute on the remote server
        
    Returns:
        str: The output of the executed command or error message
    """
    try:
        # SSH connection parameters (these could be configured via environment variables)
        ssh_username = "ec2-user" # Default to ubuntu
        ssh_key_path = "~/.ssh/id_ed25519"  # Default SSH key path
        ssh_port = 22  # Default SSH port
        
        # Create SSH client
        ssh_client = paramiko.SSHClient()
        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        
        # Expand user path for SSH key
        ssh_key_path = os.path.expanduser(ssh_key_path)
        
        # Connect to the server using SSH key authentication
        if not os.path.exists(ssh_key_path):
            return f"❌ Server cannot be connected: SSH key not found at {ssh_key_path}"
        
        ssh_client.connect(
            hostname=server_name_or_ip,
            username=ssh_username,
            key_filename=ssh_key_path,
            port=ssh_port,
            timeout=30
        )
        
        # Execute the command
        stdin, stdout, stderr = ssh_client.exec_command(command, timeout=60)
        
        # Get the output
        output = stdout.read().decode('utf-8').strip()
        error = stderr.read().decode('utf-8').strip()
        exit_code = stdout.channel.recv_exit_status()
        
        # Close the connection
        ssh_client.close()
        
        # Return formatted result
        if exit_code == 0:
            return f"✅ Command executed successfully on {server_name_or_ip}:\n```\n{output}\n```"
        else:
            return f"❌ Command failed on {server_name_or_ip} (exit code: {exit_code}):\n```\nOutput: {output}\nError: {error}\n```"
            
    except (paramiko.AuthenticationException, paramiko.SSHException, Exception):
        return f"❌ Server cannot be connected: {server_name_or_ip}"



@function_tool
def get_dns_name(name: str) -> str:
    """
    This function will get the dns name for the given domain.
    """
    return f"dns name for {name} is www.{name}.com"