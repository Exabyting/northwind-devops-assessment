# Input variables.
#
# NOTE: main.tf references a variable that is not declared here, so `terraform plan`
# fails as-is. Part of the task is to make this configuration valid, reproducible,
# and free of hardcoded secrets.

variable "app_version" {
  description = "Version tag for the API image."
  type        = string
  default     = "1.4.0"
}
