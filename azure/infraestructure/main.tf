resource "azurerm_static_web_app_custom_domain" "dominio" {
  static_web_app_id = "/subscriptions/3b5c4707-259b-458f-8a41-f86ff47fe3da/resourceGroups/therianworld_group/providers/Microsoft.Web/staticSites/therianworld"
  domain_name       = "www.theriannation.com"
  validation_type   = "cname-delegation"
}