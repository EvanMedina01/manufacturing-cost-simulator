export interface Product {
  id: number;
  code: string;
  name: string;
  description?: string;
  unit_of_measure: string;
  created_at: string;
  updated_at?: string;
}

export interface BOMItem {
  id: number;
  product_id: number;
  component_code: string;
  component_name: string;
  quantity: number;
  unit_of_measure: string;
  unit_cost: number;
  notes?: string;
}

export interface WorkCenter {
  id: number;
  code: string;
  name: string;
  description?: string;
  labor_rate_per_hour: number;
  overhead_rate_per_hour: number;
  availability_factor: number;
  created_at: string;
  updated_at?: string;
}

export interface Operation {
  id: number;
  code: string;
  name: string;
  description?: string;
  work_center_id: number;
  standard_time_minutes: number;
  setup_time_minutes: number;
  scrap_rate: number;
}

export interface Routing {
  id: number;
  product_id: number;
  operation_id: number;
  sequence: number;
}

export interface ShiftSchedule {
  id: number;
  name: string;
  description?: string;
  shifts_per_day: number;
  hours_per_shift: number;
  days_per_week: number;
  breaks_minutes_per_shift: number;
  created_at: string;
  updated_at?: string;
}

export interface ScenarioResults {
  material_cost: number;
  labor_cost: number;
  overhead_cost: number;
  total_unit_cost: number;
  total_lot_cost: number;
  total_cycle_time_minutes: number;
  total_setup_time_minutes: number;
  total_production_time_minutes: number;
  expected_good_units: number;
  oee_availability: number;
  oee_performance: number;
  oee_quality: number;
  oee_overall: number;
  capacity_utilization: number;
  throughput_per_week: number;
  operations_details?: Array<{
    operation_code: string;
    operation_name: string;
    work_center_code: string;
    standard_time_minutes: number;
    setup_time_minutes: number;
    scrap_rate: number;
    labor_cost_per_unit: number;
    overhead_cost_per_unit: number;
    total_cost_per_unit: number;
  }>;
}

export interface Scenario {
  id: number;
  product_id: number;
  shift_schedule_id?: number;
  name: string;
  description?: string;
  demand_quantity: number;
  lot_size: number;
  results?: ScenarioResults;
  created_at: string;
  updated_at?: string;
}
