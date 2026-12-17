-- Reference schema scaffold; NOT an executed migration. See 05-LLD.md for mandatory service invariants.
BEGIN;
CREATE TABLE operator_account (
  id uuid PRIMARY KEY,
  account_kind text NOT NULL CHECK (account_kind IN ('ADMIN','DEALER')),
  identifier text NOT NULL UNIQUE,
  password_hash text NOT NULL,
  password_changed_at timestamptz NOT NULL DEFAULT now(),
  is_disabled boolean NOT NULL DEFAULT false,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE auth_session (
  id uuid PRIMARY KEY,
  operator_id uuid NOT NULL REFERENCES operator_account(id),
  token_hash text NOT NULL UNIQUE,
  csrf_hash text NOT NULL,
  expires_at timestamptz NOT NULL,
  revoked_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE api_key (
  id uuid PRIMARY KEY,
  name text NOT NULL,
  token_hash text NOT NULL UNIQUE,
  business_access text NOT NULL DEFAULT 'ALL_BUSINESS' CHECK (business_access = 'ALL_BUSINESS'),
  expires_at timestamptz,
  revoked_at timestamptz,
  last_used_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE party_group (
  id uuid PRIMARY KEY,
  nickname text NOT NULL UNIQUE,
  customer_allowance_inr numeric(24,2) NOT NULL DEFAULT 100000 CHECK (customer_allowance_inr >= 0),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE legal_company (
  id uuid PRIMARY KEY,
  party_group_id uuid NOT NULL REFERENCES party_group(id),
  legal_name text NOT NULL,
  tax_identifier text,
  postal_address text NOT NULL,
  is_customer boolean NOT NULL DEFAULT false,
  is_supplier boolean NOT NULL DEFAULT false,
  trade_confirmation_phone text NOT NULL CHECK (trade_confirmation_phone ~ '^\+[0-9]{7,15}$'),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK (is_customer OR is_supplier)
);

CREATE TABLE contact (
  id uuid PRIMARY KEY,
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  name text NOT NULL,
  email text,
  phone text,
  trade_confirmation boolean NOT NULL DEFAULT false,
  delivery_communication boolean NOT NULL DEFAULT false,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK (email IS NOT NULL OR phone IS NOT NULL)
);

CREATE TABLE logistics_company (
  id uuid PRIMARY KEY,
  name text NOT NULL,
  postal_address text,
  email text,
  phone text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE formula_profile (
  id uuid PRIMARY KEY,
  code text NOT NULL,
  profile_version integer NOT NULL,
  metal text NOT NULL CHECK (metal IN ('GOLD','SILVER')),
  method text NOT NULL CHECK (method IN ('REFERENCE','OUTRIGHT','SPOT')),
  is_approved boolean NOT NULL DEFAULT false,
  gst_fraction numeric(12,8) NOT NULL CHECK (gst_fraction >= 0),
  tds_fraction numeric(12,8) NOT NULL CHECK (tds_fraction >= 0),
  tds_applicable boolean NOT NULL,
  spot_unit text,
  conversion_multiplier numeric(24,12),
  conversion_divisor numeric(24,12),
  rounding_mode text NOT NULL,
  money_scale integer NOT NULL DEFAULT 0,
  effective_from date NOT NULL,
  approved_by uuid REFERENCES operator_account(id),
  approved_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (code, profile_version)
);

CREATE TABLE own_company (
  id uuid PRIMARY KEY,
  legal_name text NOT NULL,
  postal_address text NOT NULL,
  tax_identifier text,
  logo_file_key text,
  is_active boolean NOT NULL DEFAULT true,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE document_sequence (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  kind text NOT NULL CHECK (kind IN ('DO','PRO_FORMA')),
  financial_year text NOT NULL,
  last_number integer NOT NULL DEFAULT 0 CHECK (last_number >= 0),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (own_company_id, kind, financial_year)
);

CREATE TABLE booking (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  original_nominal_kg numeric(18,6) NOT NULL CHECK (original_nominal_kg > 0),
  original_business_date date NOT NULL,
  original_terms_json jsonb NOT NULL,
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  direction text NOT NULL CHECK (direction IN ('SALE','PURCHASE')),
  metal text NOT NULL CHECK (metal IN ('GOLD','SILVER')),
  booking_ref text NOT NULL UNIQUE,
  business_date date NOT NULL,
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  unit_nominal_kg numeric(18,6) NOT NULL CHECK (unit_nominal_kg > 0),
  activity text NOT NULL CHECK (activity IN ('OPEN','CLOSED','CANCELLED','SUPERSEDED')),
  price_state text NOT NULL CHECK (price_state IN ('REFERENCE_PENDING','FIXED')),
  price_method text NOT NULL CHECK (price_method IN ('REFERENCE','OUTRIGHT','SPOT')),
  reference_rate numeric(24,8),
  premium numeric(24,8) NOT NULL DEFAULT 0,
  inclusive_rate numeric(24,8),
  spot_rate numeric(24,8),
  spot_premium numeric(24,8),
  fx_rate numeric(24,8),
  duty_rate numeric(24,8),
  formula_profile_id uuid REFERENCES formula_profile(id),
  parent_booking_id uuid REFERENCES booking(id),
  split_source_id uuid REFERENCES booking(id),
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  cancelled_outstanding_kg numeric(18,6) NOT NULL DEFAULT 0 CHECK (cancelled_outstanding_kg >= 0)
);

CREATE TABLE planned_unit (
  id uuid PRIMARY KEY,
  parent_planned_unit_id uuid REFERENCES planned_unit(id),
  booking_id uuid NOT NULL REFERENCES booking(id),
  ordinal integer NOT NULL CHECK (ordinal > 0),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (booking_id, ordinal)
);

CREATE TABLE stored_file (
  id uuid PRIMARY KEY,
  object_key text NOT NULL UNIQUE,
  sha256 text NOT NULL,
  original_name text NOT NULL,
  mime_type text NOT NULL,
  byte_count bigint NOT NULL CHECK (byte_count > 0),
  scan_status text NOT NULL CHECK (scan_status IN ('PENDING','CLEAN','QUARANTINED')),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE supplier_portion (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  purchase_booking_id uuid NOT NULL REFERENCES booking(id),
  portion_ref text NOT NULL UNIQUE,
  business_date date NOT NULL,
  requested_nominal_kg numeric(18,6) NOT NULL CHECK (requested_nominal_kg > 0),
  logistics_company_id uuid REFERENCES logistics_company(id),
  supplier_do_file_id uuid REFERENCES stored_file(id),
  packing_list_file_id uuid REFERENCES stored_file(id),
  state text NOT NULL CHECK (state IN ('REQUESTED','DOCUMENTED','PARTIALLY_RECEIVED','RECEIVED','CANCELLED')),
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE intake (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  supplier_company_id uuid NOT NULL REFERENCES legal_company(id),
  logistics_company_id uuid NOT NULL REFERENCES logistics_company(id),
  source_file_id uuid REFERENCES stored_file(id),
  external_reference text,
  attachment_hash text,
  state text NOT NULL CHECK (state IN ('DRAFT','REVIEWED','COMMITTED','CANCELLED')),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (supplier_company_id, attachment_hash)
);

CREATE TABLE intake_line (
  id uuid PRIMARY KEY,
  supplier_portion_id uuid NOT NULL REFERENCES supplier_portion(id),
  intake_id uuid NOT NULL REFERENCES intake(id),
  row_number integer NOT NULL,
  purchase_booking_id uuid NOT NULL REFERENCES booking(id),
  bar_identifier text NOT NULL,
  identity_key text NOT NULL,
  actual_kg numeric(18,6) NOT NULL CHECK (actual_kg > 0),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  brand text,
  purity text,
  duplicate_reviewed boolean NOT NULL DEFAULT false,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (intake_id, row_number)
);

CREATE TABLE opening_stock (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  supplier_company_id uuid NOT NULL REFERENCES legal_company(id),
  logistics_company_id uuid NOT NULL REFERENCES logistics_company(id),
  metal text NOT NULL CHECK (metal IN ('GOLD','SILVER')),
  bar_identifier text NOT NULL,
  brand text,
  actual_kg numeric(18,6) NOT NULL CHECK (actual_kg > 0),
  effective_date date NOT NULL,
  entered_by uuid NOT NULL REFERENCES operator_account(id),
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE physical_bar (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  opening_stock_id uuid UNIQUE REFERENCES opening_stock(id),
  intake_line_id uuid UNIQUE REFERENCES intake_line(id),
  logistics_company_id uuid NOT NULL REFERENCES logistics_company(id),
  metal text NOT NULL CHECK (metal IN ('GOLD','SILVER')),
  bar_identifier text NOT NULL,
  identity_key text NOT NULL,
  actual_kg numeric(18,6) NOT NULL CHECK (actual_kg > 0),
  availability text NOT NULL CHECK (availability IN ('PENDING','AVAILABLE','HELD','DELIVERED','QUARANTINED')),
  received_at timestamptz,
  collection_available_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((intake_line_id IS NOT NULL)::int + (opening_stock_id IS NOT NULL)::int = 1)
);

CREATE TABLE delivery (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  logistics_company_id uuid NOT NULL REFERENCES logistics_company(id),
  delivery_ref text NOT NULL UNIQUE,
  business_date date NOT NULL,
  state text NOT NULL CHECK (state IN ('DRAFT','PREPARING','AWAITING_RECEIPT','PARTIALLY_RECEIVED','COMPLETED','CANCELLED')),
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE delivery_selection (
  id uuid PRIMARY KEY,
  delivery_id uuid NOT NULL REFERENCES delivery(id),
  booking_id uuid NOT NULL REFERENCES booking(id),
  planned_unit_id uuid NOT NULL REFERENCES planned_unit(id),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  is_active boolean NOT NULL DEFAULT true,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (delivery_id, planned_unit_id)
);

CREATE TABLE allocation (
  id uuid PRIMARY KEY,
  selection_id uuid NOT NULL REFERENCES delivery_selection(id),
  bar_id uuid NOT NULL REFERENCES physical_bar(id),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  state text NOT NULL CHECK (state IN ('RESERVED','ISSUED','CONFIRMED','RELEASED')),
  confirmed_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE weight_account (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  relationship text NOT NULL CHECK (relationship IN ('CUSTOMER','SUPPLIER')),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (own_company_id, legal_company_id, relationship)
);

CREATE TABLE settlement (
  id uuid PRIMARY KEY,
  weight_account_id uuid NOT NULL REFERENCES weight_account(id),
  allocation_id uuid REFERENCES allocation(id),
  intake_line_id uuid REFERENCES intake_line(id),
  money_handling text CHECK (money_handling IN ('ADJUST_INVOICE','RECEIVE_REFUND','CARRY_MONEY_INSTRUCTION')),
  document_placement text,
  note text,
  treatment text NOT NULL CHECK (treatment IN ('NOT_CHOSEN','PRICE_ALL','CARRY_ALL','EXCESS_AUTO')),
  pricing_pending boolean NOT NULL DEFAULT false,
  credit_used_kg numeric(18,6) NOT NULL DEFAULT 0 CHECK (credit_used_kg >= 0),
  credit_effect_signed_kg numeric(18,6) NOT NULL DEFAULT 0,
  difference_kg numeric(18,6) NOT NULL,
  priced_kg numeric(18,6) NOT NULL,
  carried_kg numeric(18,6) NOT NULL,
  adjustment_rate numeric(24,8),
  formula_profile_id uuid REFERENCES formula_profile(id),
  state text NOT NULL CHECK (state IN ('DRAFT','POSTED','REVERSED')),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((allocation_id IS NOT NULL)::int + (intake_line_id IS NOT NULL)::int = 1),
  CHECK ((treatment = 'NOT_CHOSEN' AND priced_kg = 0 AND carried_kg = 0 AND credit_effect_signed_kg = 0) OR (treatment <> 'NOT_CHOSEN' AND difference_kg = priced_kg + carried_kg + credit_effect_signed_kg)),
  CHECK ((treatment = 'PRICE_ALL' AND carried_kg = 0 AND credit_effect_signed_kg = 0) OR (treatment = 'CARRY_ALL' AND priced_kg = 0 AND credit_effect_signed_kg = 0) OR (treatment = 'EXCESS_AUTO' AND carried_kg = 0) OR treatment = 'NOT_CHOSEN'),
  CHECK (abs(priced_kg) <= abs(difference_kg)),
  CHECK (priced_kg = 0 OR sign(priced_kg) = sign(difference_kg)),
  CHECK (carried_kg = 0 OR sign(carried_kg) = sign(difference_kg)),
  CHECK (priced_kg = 0 OR pricing_pending OR adjustment_rate > 0)
);

CREATE TABLE receipt (
  id uuid PRIMARY KEY,
  evidence_key text NOT NULL UNIQUE,
  confirmation_reference text NOT NULL,
  evidence_scope_reference text NOT NULL,
  evidence_payload_hash text NOT NULL,
  business_date date NOT NULL,
  booking_id uuid REFERENCES booking(id),
  supplier_portion_id uuid REFERENCES supplier_portion(id),
  delivery_id uuid REFERENCES delivery(id),
  intake_id uuid REFERENCES intake(id),
  source_key text NOT NULL UNIQUE,
  external_reference text,
  source_payload_hash text NOT NULL,
  received_at timestamptz NOT NULL,
  reference_text text NOT NULL,
  dealer_decision_reference text,
  correction_reason text,
  reverses_receipt_id uuid REFERENCES receipt(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((delivery_id IS NOT NULL)::int + (intake_id IS NOT NULL)::int + (booking_id IS NOT NULL)::int = 1),
  CHECK (reverses_receipt_id IS NULL OR (dealer_decision_reference IS NOT NULL AND correction_reason IS NOT NULL))
);

CREATE TABLE receipt_item (
  id uuid PRIMARY KEY,
  booking_id uuid NOT NULL REFERENCES booking(id),
  is_nominal_only boolean NOT NULL DEFAULT false,
  receipt_id uuid NOT NULL REFERENCES receipt(id),
  allocation_id uuid REFERENCES allocation(id),
  intake_line_id uuid REFERENCES intake_line(id),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  actual_kg numeric(18,6) CHECK (actual_kg > 0),
  effect_sign smallint NOT NULL DEFAULT 1 CHECK (effect_sign IN (-1,1)),
  is_effective boolean NOT NULL DEFAULT true,
  reverses_receipt_item_id uuid UNIQUE REFERENCES receipt_item(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((is_nominal_only AND allocation_id IS NULL AND intake_line_id IS NULL AND actual_kg IS NULL) OR (NOT is_nominal_only AND (allocation_id IS NOT NULL)::int + (intake_line_id IS NOT NULL)::int = 1 AND actual_kg IS NOT NULL)),
  UNIQUE (receipt_id, allocation_id),
  UNIQUE (receipt_id, intake_line_id)
);

CREATE TABLE receipt_reconciliation (
  id uuid PRIMARY KEY,
  receipt_item_id uuid NOT NULL REFERENCES receipt_item(id),
  allocation_id uuid REFERENCES allocation(id),
  intake_line_id uuid REFERENCES intake_line(id),
  is_effective boolean NOT NULL DEFAULT true,
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  actual_kg numeric(18,6) NOT NULL CHECK (actual_kg > 0),
  reason text NOT NULL,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((allocation_id IS NOT NULL)::int + (intake_line_id IS NOT NULL)::int = 1)
);

CREATE TABLE receipt_item_selection (
  id uuid PRIMARY KEY,
  receipt_item_id uuid NOT NULL REFERENCES receipt_item(id),
  selection_id uuid NOT NULL REFERENCES delivery_selection(id),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (receipt_item_id, selection_id)
);

CREATE TABLE weight_movement (
  id uuid PRIMARY KEY,
  business_date date NOT NULL,
  weight_account_id uuid NOT NULL REFERENCES weight_account(id),
  receipt_item_id uuid REFERENCES receipt_item(id),
  settlement_id uuid REFERENCES settlement(id),
  signed_kg numeric(18,6) NOT NULL,
  movement_type text NOT NULL CHECK (movement_type IN ('CARRY','REVERSAL','APPLICATION','OPENING','CORRECTION','PRICE_SETTLEMENT')),
  source_key text NOT NULL UNIQUE,
  reverses_movement_id uuid UNIQUE REFERENCES weight_movement(id),
  corrects_movement_id uuid REFERENCES weight_movement(id),
  reason text NOT NULL,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK (movement_type <> 'REVERSAL' OR reverses_movement_id IS NOT NULL)
);

CREATE TABLE weight_application (
  id uuid PRIMARY KEY,
  weight_account_id uuid NOT NULL REFERENCES weight_account(id),
  settlement_id uuid NOT NULL REFERENCES settlement(id),
  source_movement_id uuid NOT NULL REFERENCES weight_movement(id),
  applied_kg numeric(18,6) NOT NULL CHECK (applied_kg > 0),
  result_movement_id uuid NOT NULL UNIQUE REFERENCES weight_movement(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (settlement_id, source_movement_id)
);

CREATE TABLE carry_pricing (
  id uuid PRIMARY KEY,
  weight_account_id uuid NOT NULL REFERENCES weight_account(id),
  business_date date NOT NULL,
  priced_kg numeric(18,6) NOT NULL CHECK (priced_kg > 0),
  rate_per_kg numeric(24,8) NOT NULL CHECK (rate_per_kg > 0),
  money_handling text NOT NULL CHECK (money_handling IN ('ADJUST_INVOICE','RECEIVE_REFUND','CARRY_MONEY_INSTRUCTION')),
  document_placement text NOT NULL,
  note text,
  reason text NOT NULL,
  result_movement_id uuid NOT NULL UNIQUE REFERENCES weight_movement(id),
  state text NOT NULL CHECK (state IN ('POSTED','REVERSED')),
  reversal_movement_id uuid UNIQUE REFERENCES weight_movement(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE carry_pricing_source (
  id uuid PRIMARY KEY,
  carry_pricing_id uuid NOT NULL REFERENCES carry_pricing(id),
  source_movement_id uuid NOT NULL REFERENCES weight_movement(id),
  priced_kg numeric(18,6) NOT NULL CHECK (priced_kg > 0),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (carry_pricing_id,source_movement_id)
);

CREATE TABLE money_snapshot (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  relationship text NOT NULL CHECK (relationship IN ('CUSTOMER','SUPPLIER')),
  as_of timestamptz NOT NULL,
  known_amount numeric(24,2),
  status text NOT NULL CHECK (status IN ('UNKNOWN','SETTLED','DUE','CREDIT')),
  source_reference text NOT NULL,
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  CHECK ((status = 'UNKNOWN' AND known_amount IS NULL) OR (status <> 'UNKNOWN' AND known_amount IS NOT NULL)),
  CHECK ((status = 'SETTLED' AND known_amount = 0) OR status <> 'SETTLED')
);

CREATE TABLE payment (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  legal_company_id uuid NOT NULL REFERENCES legal_company(id),
  direction text NOT NULL CHECK (direction IN ('RECEIPT','PAYMENT')),
  amount numeric(24,2) NOT NULL CHECK (amount > 0),
  occurred_at timestamptz NOT NULL,
  source_reference text NOT NULL,
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE payment_booking (
  id uuid PRIMARY KEY,
  payment_id uuid NOT NULL REFERENCES payment(id),
  booking_id uuid NOT NULL REFERENCES booking(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (payment_id, booking_id)
);

CREATE TABLE document (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  delivery_id uuid NOT NULL REFERENCES delivery(id),
  kind text NOT NULL CHECK (kind IN ('DO','PRO_FORMA')),
  document_number text NOT NULL,
  financial_year text NOT NULL,
  sequence_number integer NOT NULL CHECK (sequence_number > 0),
  state text NOT NULL CHECK (state IN ('GENERATING','ISSUED','GENERATION_FAILED','CANCELLATION_PENDING','CANCELLED')),
  snapshot_schema_version integer NOT NULL,
  snapshot_json jsonb NOT NULL,
  snapshot_sha256 text NOT NULL,
  source_delivery_version integer NOT NULL,
  preceding_do_id uuid REFERENCES document(id),
  file_id uuid REFERENCES stored_file(id),
  issued_at timestamptz,
  cancel_reason text,
  cancelled_at timestamptz,
  accountant_cancelled_at timestamptz,
  accountant_cancellation_reference text,
  accountant_cancellation_file_id uuid REFERENCES stored_file(id),
  replaces_document_id uuid REFERENCES document(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (own_company_id, document_number),
  UNIQUE (own_company_id, kind, financial_year, sequence_number)
);

CREATE TABLE document_scope (
  id uuid PRIMARY KEY,
  document_id uuid NOT NULL REFERENCES document(id),
  allocation_id uuid NOT NULL REFERENCES allocation(id),
  is_locked boolean NOT NULL DEFAULT true,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (document_id, allocation_id)
);

CREATE TABLE signed_bill (
  id uuid PRIMARY KEY,
  delivery_id uuid NOT NULL REFERENCES delivery(id),
  file_id uuid NOT NULL REFERENCES stored_file(id),
  tally_invoice_reference text NOT NULL,
  accountant_status text NOT NULL CHECK (accountant_status IN ('PENDING','VERIFIED','CANCELLED')),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE outbox (
  id uuid PRIMARY KEY,
  aggregate_type text NOT NULL,
  aggregate_id uuid NOT NULL,
  aggregate_version integer NOT NULL,
  event_type text NOT NULL,
  payload jsonb NOT NULL,
  attempts integer NOT NULL DEFAULT 0,
  available_at timestamptz NOT NULL DEFAULT now(),
  lease_until timestamptz,
  published_at timestamptz,
  dead_lettered_at timestamptz,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (aggregate_type, aggregate_id, aggregate_version, event_type)
);

CREATE TABLE idempotency_record (
  id uuid PRIMARY KEY,
  principal_key text NOT NULL,
  operation_id text NOT NULL,
  idempotency_key text NOT NULL,
  request_hash text NOT NULL,
  response_status integer NOT NULL,
  response_json jsonb NOT NULL,
  expires_at timestamptz NOT NULL,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now(),
  UNIQUE (principal_key, operation_id, idempotency_key)
);

CREATE TABLE audit_event (
  id uuid PRIMARY KEY,
  actor_type text NOT NULL CHECK (actor_type IN ('HUMAN','API_CLIENT','SYSTEM')),
  actor_id text NOT NULL,
  request_id uuid NOT NULL,
  entity_type text NOT NULL,
  entity_id uuid NOT NULL,
  action text NOT NULL,
  reason text,
  field_changes jsonb NOT NULL,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE application_setting (
  id uuid PRIMARY KEY,
  setting_key text NOT NULL UNIQUE,
  value_json jsonb NOT NULL,
  updated_by uuid NOT NULL REFERENCES operator_account(id),
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE trade_offset (
  id uuid PRIMARY KEY,
  own_company_id uuid NOT NULL REFERENCES own_company(id),
  sale_booking_id uuid NOT NULL REFERENCES booking(id),
  purchase_booking_id uuid NOT NULL REFERENCES booking(id),
  nominal_kg numeric(18,6) NOT NULL CHECK (nominal_kg > 0),
  business_date date NOT NULL,
  note text,
  version integer NOT NULL DEFAULT 1 CHECK (version > 0),
  created_at timestamptz NOT NULL DEFAULT now()
);

CREATE UNIQUE INDEX reconciliation_active_allocation ON receipt_reconciliation(allocation_id) WHERE is_effective AND allocation_id IS NOT NULL;
CREATE UNIQUE INDEX reconciliation_active_intake ON receipt_reconciliation(intake_line_id) WHERE is_effective AND intake_line_id IS NOT NULL;
CREATE UNIQUE INDEX allocation_one_active_bar ON allocation(bar_id) WHERE state IN ('RESERVED','ISSUED','CONFIRMED');
CREATE UNIQUE INDEX settlement_active_allocation ON settlement(allocation_id) WHERE state IN ('DRAFT','POSTED') AND allocation_id IS NOT NULL;
CREATE UNIQUE INDEX settlement_active_intake_line ON settlement(intake_line_id) WHERE state IN ('DRAFT','POSTED') AND intake_line_id IS NOT NULL;
CREATE UNIQUE INDEX receipt_item_active_allocation ON receipt_item(allocation_id) WHERE effect_sign = 1 AND is_effective AND allocation_id IS NOT NULL;
CREATE UNIQUE INDEX receipt_item_active_intake_line ON receipt_item(intake_line_id) WHERE effect_sign = 1 AND is_effective AND intake_line_id IS NOT NULL;
CREATE UNIQUE INDEX allocation_one_active_selection ON allocation(selection_id) WHERE state IN ('RESERVED','ISSUED','CONFIRMED');
CREATE INDEX booking_company_date ON booking(legal_company_id,business_date,id);
CREATE INDEX booking_pending_rate ON booking(metal,business_date,id) WHERE price_state = 'REFERENCE_PENDING' AND activity = 'OPEN';
CREATE INDEX stock_fifo ON physical_bar(logistics_company_id,metal,received_at,id) WHERE availability = 'AVAILABLE';
CREATE INDEX bar_identity_review ON physical_bar(identity_key);
CREATE INDEX delivery_date_company ON delivery(business_date,legal_company_id,id);
CREATE INDEX weight_account_history ON weight_movement(weight_account_id,business_date,created_at,id);
CREATE INDEX money_as_of ON money_snapshot(legal_company_id,relationship,as_of DESC,created_at DESC);
CREATE INDEX document_pending ON document(state,created_at);
CREATE INDEX locked_document_scope ON document_scope(allocation_id) WHERE is_locked;
CREATE INDEX outbox_ready ON outbox(available_at,created_at,id) WHERE published_at IS NULL AND dead_lettered_at IS NULL;
CREATE INDEX audit_entity_history ON audit_event(entity_type,entity_id,created_at,id);
-- Add FK-column indexes after query-plan review; cascade deletes intentionally absent.
-- Domain services MUST prohibit UPDATE/DELETE of posted receipt/movement/audit/snapshot histories.
-- Scope locks, immutable snapshots, nominal entitlement, company/metal coherence and legal transitions require services.
COMMIT;
