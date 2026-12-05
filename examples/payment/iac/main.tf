# Positive fixture: IaC tags for the containers of the reference example.
resource "fake_container" "api" {
  tags = {
    ArchID = "SYS-PAY.CNT-API"
  }
}

resource "fake_database" "ledger" {
  arch_id = "SYS-PAY.CNT-LEDGER"
}

resource "fake_queue" "events" {
  tags = {
    ArchID = "SYS-PAY.CNT-EVENTS"
  }
}

resource "fake_cache" "cache" {
  tags = {
    ArchID = "SYS-PAY.CNT-CACHE"
  }
}
