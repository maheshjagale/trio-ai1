
variable "resource_group_name" {
  description = "Name of the resource group"
  type        = string 
  default     = "azure-rg-terraform"
}

variable "location" {
  description = "Azure region to deploy resource"
  type        = string
  default     = "Central India"
}

variable "vm_name" {
  description = "Virtual Machine name" 
  type        = string 
  default     = "azure-vm1"
}

variable "admin_username" {
  description = "Admin username for VM"
  type        = string
  default     = "azureuser"
}

