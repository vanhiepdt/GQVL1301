import React, { useState, useEffect } from 'react';
import { Card, Row, Col, Statistic, List, Tag, message } from 'antd';
import { FileTextOutlined, CheckCircleOutlined, ClockCircleOutlined, DollarOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { contractAPI } from '../services/api';

const Dashboard = () => {
  const [stats, setStats] = useState({
    total: 0,
    approved: 0,
    pending: 0,
    totalAmount: 0,
  });
  const [recentContracts, setRecentContracts] = useState([]);
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    setLoading(true);
    try {
      const response = await contractAPI.list({ limit: 100 }); // Get more contracts for stats
      const contracts = response.data.items; // Changed: response now has items property

      // Calculate stats
      const total = response.data.total; // Use total from response
      const approved = contracts.filter(c => c.status === 'APPROVED').length;
      const pending = contracts.filter(c => c.status === 'PENDING').length;
      const totalAmount = contracts.reduce((sum, c) => sum + (c.loan_amount || 0), 0);

      setStats({ total, approved, pending, totalAmount });
      setRecentContracts(contracts.slice(0, 5)); // Get 5 most recent
    } catch (error) {
      message.error('Không thể tải dữ liệu');
    } finally {
      setLoading(false);
    }
  };

  const statusMap = {
    APPROVED: { color: 'success', text: 'Đã duyệt' },
    PENDING: { color: 'warning', text: 'Chờ duyệt' },
    REJECTED: { color: 'error', text: 'Từ chối' },
  };

  return (
    <div>
      <h1 style={{ marginBottom: 24 }}>📊 Tổng quan</h1>

      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card loading={loading}>
            <Statistic
              title="Tổng hợp đồng"
              value={stats.total}
              prefix={<FileTextOutlined />}
              valueStyle={{ color: '#3f8600' }}
            />
          </Card>
        </Col>

        <Col xs={24} sm={12} lg={6}>
          <Card loading={loading}>
            <Statistic
              title="Đã duyệt"
              value={stats.approved}
              prefix={<CheckCircleOutlined />}
              valueStyle={{ color: '#1890ff' }}
            />
          </Card>
        </Col>

        <Col xs={24} sm={12} lg={6}>
          <Card loading={loading}>
            <Statistic
              title="Chờ duyệt"
              value={stats.pending}
              prefix={<ClockCircleOutlined />}
              valueStyle={{ color: '#faad14' }}
            />
          </Card>
        </Col>

        <Col xs={24} sm={12} lg={6}>
          <Card loading={loading}>
            <Statistic
              title="Tổng giá trị"
              value={stats.totalAmount}
              prefix={<DollarOutlined />}
              suffix="VNĐ"
              valueStyle={{ color: '#cf1322' }}
            />
          </Card>
        </Col>
      </Row>

      <Card title="Hợp đồng gần đây" style={{ marginTop: 24 }} loading={loading}>
        <List
          dataSource={recentContracts}
          locale={{ emptyText: 'Chưa có hợp đồng nào' }}
          renderItem={(contract) => (
            <List.Item
              actions={[
                <Tag color={statusMap[contract.status]?.color}>
                  {statusMap[contract.status]?.text || contract.status}
                </Tag>,
                <a onClick={() => navigate(`/contracts/${contract.id}`)}>Xem chi tiết</a>
              ]}
            >
              <List.Item.Meta
                title={contract.full_contract_number}
                description={
                  <div>
                    <div><strong>{contract.borrower_name}</strong></div>
                    <div>
                      Số tiền: {contract.loan_amount?.toLocaleString('vi-VN')} VNĐ |
                      Kỳ hạn: {contract.term_months} tháng
                    </div>
                    <div style={{ fontSize: '12px', color: '#999' }}>
                      Ngày tạo: {new Date(contract.created_at).toLocaleString('vi-VN')}
                    </div>
                  </div>
                }
              />
            </List.Item>
          )}
        />
      </Card>
    </div>
  );
};

export default Dashboard;

