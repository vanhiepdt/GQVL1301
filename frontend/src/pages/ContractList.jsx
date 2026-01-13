import React, { useState, useEffect } from 'react';
import { Table, Button, Space, Tag, message, Tooltip, Input, Select, DatePicker, InputNumber, Card, Row, Col } from 'antd';
import { PlusOutlined, EyeOutlined, FilePdfOutlined, FileWordOutlined, SearchOutlined, FilterOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { contractAPI } from '../services/api';
import dayjs from 'dayjs';

const { RangePicker } = DatePicker;
const { Option } = Select;

const ContractList = () => {
  const [contracts, setContracts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [total, setTotal] = useState(0);
  const [pagination, setPagination] = useState({ current: 1, pageSize: 10 });

  // Filter states
  const [searchText, setSearchText] = useState('');
  const [statusFilter, setStatusFilter] = useState(null);
  const [dateRange, setDateRange] = useState(null);
  const [amountRange, setAmountRange] = useState({ min: null, max: null });
  const [showFilters, setShowFilters] = useState(false);

  // Sort states
  const [sortBy, setSortBy] = useState('created_at');
  const [sortOrder, setSortOrder] = useState('desc');

  const navigate = useNavigate();

  useEffect(() => {
    fetchContracts();
  }, [pagination.current, pagination.pageSize, searchText, statusFilter, dateRange, amountRange, sortBy, sortOrder]);

  const fetchContracts = async () => {
    setLoading(true);
    try {
      const params = {
        skip: (pagination.current - 1) * pagination.pageSize,
        limit: pagination.pageSize,
        sort_by: sortBy,
        sort_order: sortOrder,
      };

      if (searchText) params.search = searchText;
      if (statusFilter) params.status = statusFilter;
      if (dateRange && dateRange[0] && dateRange[1]) {
        params.date_from = dateRange[0].format('YYYY-MM-DD');
        params.date_to = dateRange[1].format('YYYY-MM-DD');
      }
      if (amountRange.min) params.amount_min = amountRange.min;
      if (amountRange.max) params.amount_max = amountRange.max;

      const response = await contractAPI.list(params);
      setContracts(response.data.items);
      setTotal(response.data.total);
    } catch (error) {
      message.error('Không thể tải danh sách hợp đồng');
    } finally {
      setLoading(false);
    }
  };

  const handleTableChange = (newPagination, filters, sorter) => {
    setPagination({
      current: newPagination.current,
      pageSize: newPagination.pageSize,
    });

    // Handle sorting
    if (sorter.field) {
      const fieldMap = {
        'loan_amount': 'amount',
        'term_months': 'term_months',
        'disbursement_date': 'created_at',
        'full_contract_number': 'created_at',
      };

      setSortBy(fieldMap[sorter.field] || 'created_at');
      setSortOrder(sorter.order === 'ascend' ? 'asc' : 'desc');
    }
  };

  const handleSearch = (value) => {
    setSearchText(value);
    setPagination({ ...pagination, current: 1 });
  };

  const handleClearFilters = () => {
    setSearchText('');
    setStatusFilter(null);
    setDateRange(null);
    setAmountRange({ min: null, max: null });
    setPagination({ ...pagination, current: 1 });
  };

  const columns = [
    {
      title: 'Số hợp đồng',
      dataIndex: 'full_contract_number',
      key: 'full_contract_number',
      width: 150,
      sorter: true,
    },
    {
      title: 'Người vay',
      dataIndex: 'borrower_name',
      key: 'borrower_name',
    },
    {
      title: 'Xã/Phường',
      dataIndex: 'commune_name',
      key: 'commune_name',
      width: 120,
    },
    {
      title: 'Thôn/Bản',
      dataIndex: 'village_name',
      key: 'village_name',
      width: 120,
    },
    {
      title: 'Số tiền (VNĐ)',
      dataIndex: 'loan_amount',
      key: 'loan_amount',
      render: (amount) => amount?.toLocaleString('vi-VN'),
      align: 'right',
      sorter: true,
    },
    {
      title: 'Thời hạn vay',
      dataIndex: 'term_months',
      key: 'term_months',
      render: (months) => `${months} tháng`,
      align: 'center',
      width: 120,
      sorter: true,
    },
    {
      title: 'Ngày giải ngân',
      dataIndex: 'disbursement_date',
      key: 'disbursement_date',
      render: (date) => new Date(date).toLocaleDateString('vi-VN'),
      width: 120,
      sorter: true,
    },
    {
      title: 'Trạng thái',
      dataIndex: 'status',
      key: 'status',
      width: 120,
      render: (status) => {
        const statusMap = {
          APPROVED: { color: 'success', text: 'Đã duyệt' },
          PENDING: { color: 'warning', text: 'Chờ duyệt' },
          REJECTED: { color: 'error', text: 'Từ chối' },
          ACTIVE: { color: 'processing', text: 'Đang hoạt động' },
          COMPLETED: { color: 'default', text: 'Hoàn thành' },
          CANCELLED: { color: 'default', text: 'Đã hủy' },
        };
        const s = statusMap[status] || { color: 'default', text: status };
        return <Tag color={s.color}>{s.text}</Tag>;
      },
    },
    {
      title: 'Thao tác',
      key: 'action',
      width: 150,
      fixed: 'right',
      render: (_, record) => (
        <Space size="small">
          <Tooltip title="Xem chi tiết">
            <Button
              type="link"
              size="small"
              icon={<EyeOutlined />}
              onClick={() => navigate(`/contracts/${record.id}`)}
            />
          </Tooltip>
          {record.pdf_url && (
            <Tooltip title="Tải PDF">
              <Button
                type="link"
                size="small"
                icon={<FilePdfOutlined />}
                onClick={() => window.open(record.pdf_url, '_blank')}
              />
            </Tooltip>
          )}
          {record.docx_url && (
            <Tooltip title="Tải DOCX">
              <Button
                type="link"
                size="small"
                icon={<FileWordOutlined />}
                onClick={() => window.open(record.docx_url, '_blank')}
              />
            </Tooltip>
          )}
        </Space>
      ),
    },
  ];

  return (
    <div>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h1>📋 Danh sách Hợp đồng</h1>
        <Button
          type="primary"
          icon={<PlusOutlined />}
          onClick={() => navigate('/contracts/new')}
        >
          Tạo hợp đồng mới
        </Button>
      </div>

      {/* Search Bar */}
      <Card style={{ marginBottom: 16 }}>
        <Row gutter={16}>
          <Col span={12}>
            <Input.Search
              placeholder="Tìm kiếm theo số hợp đồng, tên người vay, CMND..."
              allowClear
              enterButton={<SearchOutlined />}
              size="large"
              onSearch={handleSearch}
              onChange={(e) => !e.target.value && handleSearch('')}
            />
          </Col>
          <Col span={12} style={{ textAlign: 'right' }}>
            <Space>
              <Button
                icon={<FilterOutlined />}
                onClick={() => setShowFilters(!showFilters)}
              >
                {showFilters ? 'Ẩn bộ lọc' : 'Hiện bộ lọc'}
              </Button>
              <Button onClick={handleClearFilters}>
                Xóa bộ lọc
              </Button>
            </Space>
          </Col>
        </Row>

        {/* Filter Panel */}
        {showFilters && (
          <Row gutter={16} style={{ marginTop: 16 }}>
            <Col span={6}>
              <label>Trạng thái:</label>
              <Select
                style={{ width: '100%', marginTop: 8 }}
                placeholder="Chọn trạng thái"
                allowClear
                value={statusFilter}
                onChange={(value) => {
                  setStatusFilter(value);
                  setPagination({ ...pagination, current: 1 });
                }}
              >
                <Option value="PENDING">Chờ duyệt</Option>
                <Option value="APPROVED">Đã duyệt</Option>
                <Option value="REJECTED">Từ chối</Option>
                <Option value="ACTIVE">Đang hoạt động</Option>
                <Option value="COMPLETED">Hoàn thành</Option>
                <Option value="CANCELLED">Đã hủy</Option>
              </Select>
            </Col>
            <Col span={8}>
              <label>Ngày giải ngân:</label>
              <RangePicker
                style={{ width: '100%', marginTop: 8 }}
                format="DD/MM/YYYY"
                value={dateRange}
                onChange={(dates) => {
                  setDateRange(dates);
                  setPagination({ ...pagination, current: 1 });
                }}
              />
            </Col>
            <Col span={5}>
              <label>Số tiền từ (VNĐ):</label>
              <InputNumber
                style={{ width: '100%', marginTop: 8 }}
                placeholder="Tối thiểu"
                formatter={value => `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                parser={value => value.replace(/\$\s?|(,*)/g, '')}
                value={amountRange.min}
                onChange={(value) => {
                  setAmountRange({ ...amountRange, min: value });
                  setPagination({ ...pagination, current: 1 });
                }}
              />
            </Col>
            <Col span={5}>
              <label>Số tiền đến (VNĐ):</label>
              <InputNumber
                style={{ width: '100%', marginTop: 8 }}
                placeholder="Tối đa"
                formatter={value => `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                parser={value => value.replace(/\$\s?|(,*)/g, '')}
                value={amountRange.max}
                onChange={(value) => {
                  setAmountRange({ ...amountRange, max: value });
                  setPagination({ ...pagination, current: 1 });
                }}
              />
            </Col>
          </Row>
        )}
      </Card>

      <Table
        columns={columns}
        dataSource={contracts}
        loading={loading}
        rowKey="id"
        pagination={{
          current: pagination.current,
          pageSize: pagination.pageSize,
          total: total,
          showSizeChanger: true,
          showTotal: (total) => `Tổng ${total} hợp đồng`,
          pageSizeOptions: ['10', '20', '50', '100'],
        }}
        onChange={handleTableChange}
      />
    </div>
  );
};

export default ContractList;

