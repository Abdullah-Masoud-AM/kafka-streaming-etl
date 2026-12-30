USE tolldata;

CREATE TABLE livetolldata (
    timestamp     DATETIME,   -- when the vehicle passed
    vehicle_id    INT,        -- vehicle number
    vehicle_type  CHAR(15),   -- car, truck, etc.
    toll_plaza_id SMALLINT    -- which toll plaza
);