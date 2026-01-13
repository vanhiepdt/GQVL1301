import React, { useState, useEffect } from 'react';
import { Form, Input, InputNumber, DatePicker, Select, Button, Card, Row, Col, message, Checkbox, Radio, Spin } from 'antd';
import { EditOutlined, ArrowLeftOutlined } from '@ant-design/icons';
import { useNavigate, useParams } from 'react-router-dom';
import { contractAPI, masterDataAPI, branchOfficeAPI } from '../services/api';
import dayjs from 'dayjs';

const ContractEdit = () => {
  const { id } = useParams();
  const [form] = Form.useForm();
  const [loading, setLoading] = useState(false);
  const [initialLoading, setInitialLoading] = useState(true);
  const [contract, setContract] = useState(null);

  // Master data
  const [provinces, setProvinces] = useState([]);
  const [communes, setCommunes] = useState([]);
  const [villages, setVillages] = useState([]);
  
  // Branch office
  const [branchOffices, setBranchOffices] = useState([]);
  const [selectedBranchOffice, setSelectedBranchOffice] = useState(null);
  const [isEditingBranchOffice, setIsEditingBranchOffice] = useState(true);
  const [hasAuthorization, setHasAuthorization] = useState(false);
  
  // Location
  const [selectedProvinceId, setSelectedProvinceId] = useState(null);
  const [selectedCommuneId, setSelectedCommuneId] = useState(null);
  const [selectedVillageId, setSelectedVillageId] = useState(null);
  
  // Loan info
  const [loanAmount, setLoanAmount] = useState(0);
  const [loanTerm, setLoanTerm] = useState(12);
  const [disbursementDate, setDisbursementDate] = useState(null);
  const [repaymentPeriod, setRepaymentPeriod] = useState(12);
  const [finalRepaymentDate, setFinalRepaymentDate] = useState(null);
  const [amountInWords, setAmountInWords] = useState('');
  const [contractDate, setContractDate] = useState(dayjs());

  // ID card expiry
  const [idCardExpiry, setIdCardExpiry] = useState(null);
  const [isIdCardExpired, setIsIdCardExpired] = useState(false);
  
  const navigate = useNavigate();

  useEffect(() => {
    fetchContract();
    fetchProvinces();
    fetchBranchOffices();
  }, [id]);

  const fetchContract = async () => {
    try {
      setInitialLoading(true);
      const response = await contractAPI.get(id);
      const contractData = response.data;
      setContract(contractData);

      // Populate form with contract data
      const borrowerInfo = contractData.borrower_info;
      const loanInfo = contractData.loan_info;
      const branchOfficeInfo = contractData.branch_office_info;
      const locationInfo = contractData.location_info;

      // Set states
      setLoanAmount(loanInfo.amount);
      setLoanTerm(loanInfo.term_months);
      setRepaymentPeriod(loanInfo.repayment_period_months);
      setDisbursementDate(dayjs(loanInfo.disbursement_date));
      setFinalRepaymentDate(dayjs(loanInfo.final_repayment_date));
      setAmountInWords(numberToVietnameseWords(loanInfo.amount));
      setContractDate(dayjs(contractData.contract_date || contractData.created_at));
      setHasAuthorization(branchOfficeInfo.has_authorization);
      setSelectedProvinceId(locationInfo.province_id);
      setSelectedCommuneId(locationInfo.commune_id);
      setSelectedVillageId(locationInfo.village_id);
      setIsEditingBranchOffice(false);

      // Load communes and villages for selected location
      await fetchCommunes(locationInfo.province_id);
      await fetchVillages(locationInfo.commune_id);

      // Set form values
      form.setFieldsValue({
        // Contract date
        contract_date: dayjs(contractData.contract_date || contractData.created_at),

        // Location
        province_id: locationInfo.province_id,
        commune_id: locationInfo.commune_id,
        village_id: locationInfo.village_id,

        // Branch office
        branch_office_name: branchOfficeInfo.name,
        branch_office_address: branchOfficeInfo.address,
        branch_office_phone: branchOfficeInfo.phone,
        branch_office_representative_name: branchOfficeInfo.representative_name,
        branch_office_representative_position: branchOfficeInfo.representative_position,
        branch_office_has_authorization: branchOfficeInfo.has_authorization,
        branch_office_authorization_number: branchOfficeInfo.authorization_number,

        // Borrower
        full_name: borrowerInfo.full_name,
        id_card_number: borrowerInfo.id_card_number,
        id_card_type: borrowerInfo.id_card_type,
        id_card_issue_date: dayjs(borrowerInfo.id_card_issue_date),
        id_card_issue_place: borrowerInfo.id_card_issue_place,
        date_of_birth: dayjs(borrowerInfo.date_of_birth),
        phone: borrowerInfo.phone,
        current_address: borrowerInfo.current_address,
        residence_type: borrowerInfo.residence_type,

        // Loan
        amount: loanInfo.amount,
        term_months: loanInfo.term_months,
        purpose: loanInfo.purpose,
        employees_created: loanInfo.employees_created,
        disbursement_date: dayjs(loanInfo.disbursement_date),
      });

      // Calculate ID card expiry
      const expiry = calculateIdCardExpiry(dayjs(borrowerInfo.date_of_birth), dayjs(borrowerInfo.id_card_issue_date));
      setIdCardExpiry(expiry);
      setIsIdCardExpired(expiry && expiry.isBefore(dayjs()));

    } catch (error) {
      message.error('Không thể tải thông tin hợp đồng');
      navigate('/contracts');
    } finally {
      setInitialLoading(false);
    }
  };

  const fetchProvinces = async () => {
    try {
      const response = await masterDataAPI.getProvinces();
      setProvinces(response.data);
    } catch (error) {
      message.error('Không thể tải danh sách tỉnh');
    }
  };

  const fetchCommunes = async (provinceId) => {
    try {
      const response = await masterDataAPI.getCommunes(provinceId);
      setCommunes(response.data);
      setVillages([]);
    } catch (error) {
      message.error('Không thể tải danh sách xã');
    }
  };

  const fetchVillages = async (communeId) => {
    try {
      const response = await masterDataAPI.getVillages(communeId);
      setVillages(response.data);
      form.setFieldsValue({ village_id: undefined });
    } catch (error) {
      message.error('Không thể tải danh sách thôn');
    }
  };

  const fetchBranchOffices = async () => {
    try {
      const response = await branchOfficeAPI.list();
      setBranchOffices(response.data);
      
      if (response.data.length === 0) {
        setIsEditingBranchOffice(true);
      } else {
        setIsEditingBranchOffice(false);
        const firstOffice = response.data[0];
        setSelectedBranchOffice(firstOffice);
        setHasAuthorization(firstOffice.has_authorization);
        form.setFieldsValue({
          branch_office_name: firstOffice.name,
          branch_office_address: firstOffice.address,
          branch_office_phone: firstOffice.phone,
          branch_office_representative_name: firstOffice.representative_name,
          branch_office_representative_position: firstOffice.representative_position,
          branch_office_has_authorization: firstOffice.has_authorization,
          branch_office_authorization_number: firstOffice.authorization_number,
        });
      }
    } catch (error) {
      message.error('Không thể tải danh sách phòng giao dịch');
    }
  };

  const handleBranchOfficeSelect = (value) => {
    const office = branchOffices.find(o => o.id === value);
    if (office) {
      setSelectedBranchOffice(office);
      setHasAuthorization(office.has_authorization);
      form.setFieldsValue({
        branch_office_name: office.name,
        branch_office_address: office.address,
        branch_office_phone: office.phone,
        branch_office_representative_name: office.representative_name,
        branch_office_representative_position: office.representative_position,
        branch_office_has_authorization: office.has_authorization,
        branch_office_authorization_number: office.authorization_number,
      });
    }
  };

  const calculateRepaymentPeriod = (termMonths) => {
    if (termMonths <= 24) {
      return termMonths;
    } else if (termMonths <= 60) {
      return 24;
    } else {
      return 36;
    }
  };

  const handleLoanTermChange = (value) => {
    setLoanTerm(value);
    const period = calculateRepaymentPeriod(value);
    setRepaymentPeriod(period);

    if (disbursementDate) {
      const finalDate = dayjs(disbursementDate).add(value, 'month');
      setFinalRepaymentDate(finalDate);
    }
  };

  const handleDisbursementDateChange = (date) => {
    setDisbursementDate(date);

    if (date && loanTerm) {
      const finalDate = dayjs(date).add(loanTerm, 'month');
      setFinalRepaymentDate(finalDate);
    }
  };

  const numberToVietnameseWords = (num) => {
    if (num === 0) return 'Không đồng';

    const millions = Math.floor(num / 1000000);
    const thousands = Math.floor((num % 1000000) / 1000);

    let result = '';
    if (millions > 0) {
      result += `${millions} triệu`;
    }
    if (thousands > 0) {
      result += (result ? ' ' : '') + `${thousands} nghìn`;
    }
    result += ' đồng';

    return result.charAt(0).toUpperCase() + result.slice(1);
  };

  const handleLoanAmountChange = (value) => {
    setLoanAmount(value);
    if (value) {
      const words = numberToVietnameseWords(value);
      setAmountInWords(words);
    } else {
      setAmountInWords('');
    }
  };

  const calculateIdCardExpiry = (dateOfBirth, issueDate) => {
    if (!dateOfBirth || !issueDate) return null;

    const ageMilestones = [14, 25, 40, 60];
    const birthDate = dayjs(dateOfBirth);
    const issueDateObj = dayjs(issueDate);

    // Tính tuổi tại ngày cấp
    const ageAtIssue = issueDateObj.diff(birthDate, 'year');

    // Tìm mốc tuổi tiếp theo
    let nextMilestone = null;
    for (const milestone of ageMilestones) {
      if (ageAtIssue < milestone) {
        nextMilestone = milestone;
        break;
      }
    }

    // Nếu đã quá 60 tuổi, không có thời hạn
    if (!nextMilestone) {
      return birthDate.add(100, 'year');
    }

    // Kiểm tra xem có cấp trong vòng 2 năm trước mốc không
    const yearsToMilestone = nextMilestone - ageAtIssue;

    if (yearsToMilestone <= 2) {
      // Được dùng đến mốc tiếp theo
      const nextNextMilestone = ageMilestones[ageMilestones.indexOf(nextMilestone) + 1];
      if (nextNextMilestone) {
        return birthDate.add(nextNextMilestone, 'year');
      } else {
        return birthDate.add(100, 'year');
      }
    } else {
      // Dùng đến mốc hiện tại
      return birthDate.add(nextMilestone, 'year');
    }
  };

  const handleIdCardDatesChange = () => {
    const dateOfBirth = form.getFieldValue('date_of_birth');
    const issueDate = form.getFieldValue('id_card_issue_date');

    if (dateOfBirth && issueDate) {
      const expiry = calculateIdCardExpiry(dateOfBirth, issueDate);
      setIdCardExpiry(expiry);

      // Kiểm tra xem đã hết hạn chưa
      const today = dayjs();
      setIsIdCardExpired(expiry && expiry.isBefore(today));
    }
  };

  // Auto-fill current address from location
  useEffect(() => {
    if (selectedProvinceId && selectedCommuneId && selectedVillageId) {
      const province = provinces.find(p => p.id === selectedProvinceId);
      const commune = communes.find(c => c.id === selectedCommuneId);
      const village = villages.find(v => v.id === selectedVillageId);

      if (province && commune && village) {
        const address = `Thôn ${village.name}, ${commune.name}, ${province.name}`;
        form.setFieldsValue({ current_address: address });
      }
    }
  }, [selectedProvinceId, selectedCommuneId, selectedVillageId, provinces, communes, villages, form]);

  const onFinish = async (values) => {
    setLoading(true);
    try {
      // Validate required fields
      if (!finalRepaymentDate) {
        message.error('Vui lòng chọn ngày giải ngân và thời hạn vay');
        setLoading(false);
        return;
      }

      // Save branch office if editing
      if (isEditingBranchOffice) {
        const branchOfficeData = {
          name: values.branch_office_name,
          address: values.branch_office_address,
          phone: values.branch_office_phone,
          representative_name: values.branch_office_representative_name,
          representative_position: values.branch_office_representative_position,
          has_authorization: values.branch_office_has_authorization || false,
          authorization_number: values.branch_office_authorization_number || null,
        };
        await branchOfficeAPI.create(branchOfficeData);
      }

      // Prepare contract data
      const data = {
        branch_office_info: {
          name: values.branch_office_name,
          address: values.branch_office_address,
          phone: values.branch_office_phone,
          representative_name: values.branch_office_representative_name,
          representative_position: values.branch_office_representative_position,
          has_authorization: values.branch_office_has_authorization || false,
          authorization_number: values.branch_office_authorization_number || null,
        },
        borrower_info: {
          full_name: values.full_name,
          id_card_number: values.id_card_number,
          id_card_type: values.id_card_type,
          id_card_issue_date: values.id_card_issue_date.format('YYYY-MM-DD'),
          id_card_issue_place: values.id_card_issue_place || 'Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư',
          date_of_birth: values.date_of_birth.format('YYYY-MM-DD'),
          phone: values.phone,
          current_address: values.current_address,
          residence_type: values.residence_type,
        },
        loan_info: {
          amount: values.amount,
          term_months: loanTerm,
          repayment_period_months: repaymentPeriod,
          employees_created: values.employees_created,
          purpose: values.purpose,
          disbursement_date: values.disbursement_date.format('YYYY-MM-DD'),
          final_repayment_date: finalRepaymentDate.format('YYYY-MM-DD'),
        },
        location_info: {
          province_id: values.province_id,
          commune_id: values.commune_id,
          village_id: values.village_id,
        },
        contract_date: contractDate.format('YYYY-MM-DD'),
      };

      await contractAPI.update(id, data);
      message.success('Cập nhật hợp đồng thành công!');
      navigate(`/contracts/${id}`);
    } catch (error) {
      console.error('Error updating contract:', error);

      // Show detailed error message
      let errorMessage = 'Có lỗi xảy ra khi cập nhật hợp đồng';
      if (error.response?.data?.detail) {
        if (typeof error.response.data.detail === 'string') {
          errorMessage = error.response.data.detail;
        } else if (Array.isArray(error.response.data.detail)) {
          errorMessage = error.response.data.detail.map(e => e.msg).join(', ');
        }
      }

      message.error(errorMessage, 5); // Show for 5 seconds
    } finally {
      setLoading(false);
    }
  };

  if (initialLoading) {
    return (
      <div style={{ textAlign: 'center', padding: '50px' }}>
        <Spin size="large" />
        <p>Đang tải dữ liệu hợp đồng...</p>
      </div>
    );
  }

  if (!contract) {
    return <div>Không tìm thấy hợp đồng</div>;
  }

  return (
    <div style={{ padding: '24px' }}>
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: 16 }}>
        <h1>✏️ Chỉnh sửa Hợp đồng: {contract.full_contract_number}</h1>
        <Button icon={<ArrowLeftOutlined />} onClick={() => navigate(`/contracts/${id}`)}>
          Quay lại
        </Button>
      </div>

      <Card>
        <Form
          form={form}
          layout="vertical"
          onFinish={onFinish}
        >
          {/* Contract Date */}
          <Card title="Thông tin hợp đồng" style={{ marginBottom: 16 }}>
            <Form.Item
              label="Ngày hợp đồng"
              name="contract_date"
              initialValue={dayjs()}
            >
              <DatePicker
                style={{ width: '100%' }}
                format="DD/MM/YYYY"
                onChange={(date) => setContractDate(date)}
              />
            </Form.Item>
          </Card>

          {/* Location Info - MOVED TO TOP */}
          <Card
            title="Thông tin địa điểm"
            style={{ marginBottom: 16 }}
          >
            <Row gutter={16}>
              <Col span={8}>
                <Form.Item
                  label="Tỉnh"
                  name="province_id"
                  rules={[{ required: true, message: 'Vui lòng chọn tỉnh' }]}
                >
                  <Select
                    placeholder="Chọn tỉnh"
                    onChange={(value) => {
                      setSelectedProvinceId(value);
                      fetchCommunes(value);
                    }}
                    showSearch
                    optionFilterProp="children"
                  >
                    {provinces.map(province => (
                      <Select.Option key={province.id} value={province.id}>
                        {province.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Xã/Phường"
                  name="commune_id"
                  rules={[{ required: true, message: 'Vui lòng chọn xã' }]}
                >
                  <Select
                    placeholder="Chọn xã/phường"
                    onChange={(value) => {
                      setSelectedCommuneId(value);
                      fetchVillages(value);
                    }}
                    showSearch
                    optionFilterProp="children"
                  >
                    {communes.map(commune => (
                      <Select.Option key={commune.id} value={commune.id}>
                        {commune.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Thôn"
                  name="village_id"
                  rules={[{ required: true, message: 'Vui lòng chọn thôn' }]}
                >
                  <Select
                    placeholder="Chọn thôn"
                    onChange={(value) => setSelectedVillageId(value)}
                    showSearch
                    optionFilterProp="children"
                  >
                    {villages.map(village => (
                      <Select.Option key={village.id} value={village.id}>
                        {village.name}
                      </Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
            </Row>
          </Card>

          {/* Branch Office Section */}
          <Card
            title="Thông tin Phòng giao dịch"
            style={{ marginBottom: 16 }}
            extra={
              branchOffices.length > 0 && (
                <Button
                  icon={<EditOutlined />}
                  onClick={() => setIsEditingBranchOffice(!isEditingBranchOffice)}
                >
                  {isEditingBranchOffice ? 'Hủy sửa' : 'Sửa'}
                </Button>
              )
            }
          >
            {branchOffices.length >= 2 && !isEditingBranchOffice && (
              <Form.Item label="Chọn phòng giao dịch đã lưu">
                <Select
                  placeholder="Chọn phòng giao dịch"
                  onChange={handleBranchOfficeSelect}
                  value={selectedBranchOffice?.id}
                >
                  {branchOffices.map(office => (
                    <Select.Option key={office.id} value={office.id}>
                      {office.name} - {office.representative_name}
                    </Select.Option>
                  ))}
                </Select>
              </Form.Item>
            )}

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Tên Phòng giao dịch"
                  name="branch_office_name"
                  rules={[{ required: true, message: 'Vui lòng nhập tên phòng giao dịch' }]}
                >
                  <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Địa chỉ PGD"
                  name="branch_office_address"
                  rules={[{ required: true, message: 'Vui lòng nhập địa chỉ' }]}
                >
                  <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item
                  label="Điện thoại PGD"
                  name="branch_office_phone"
                  rules={[{ required: true, message: 'Vui lòng nhập số điện thoại' }]}
                >
                  <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Người đại diện"
                  name="branch_office_representative_name"
                  rules={[{ required: true, message: 'Vui lòng nhập tên người đại diện' }]}
                >
                  <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Chức vụ"
                  name="branch_office_representative_position"
                  rules={[{ required: true, message: 'Vui lòng nhập chức vụ' }]}
                >
                  <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Giấy ủy quyền"
                  name="branch_office_has_authorization"
                  valuePropName="checked"
                >
                  <Checkbox
                    disabled={!isEditingBranchOffice && branchOffices.length > 0}
                    onChange={(e) => setHasAuthorization(e.target.checked)}
                  >
                    Có giấy ủy quyền
                  </Checkbox>
                </Form.Item>
              </Col>
              {hasAuthorization && (
                <Col span={12}>
                  <Form.Item
                    label="Số giấy ủy quyền"
                    name="branch_office_authorization_number"
                  >
                    <Input disabled={!isEditingBranchOffice && branchOffices.length > 0} />
                  </Form.Item>
                </Col>
              )}
            </Row>
          </Card>

          {/* Borrower Info Section */}
          <Card title="Thông tin người vay" style={{ marginBottom: 16 }}>
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Họ và tên"
                  name="full_name"
                  rules={[{ required: true, message: 'Vui lòng nhập họ tên' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Ngày sinh"
                  name="date_of_birth"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày sinh' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleIdCardDatesChange}
                  />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Loại giấy tờ"
                  name="id_card_type"
                  rules={[{ required: true, message: 'Vui lòng chọn loại giấy tờ' }]}
                >
                  <Radio.Group>
                    <Radio value="Thẻ căn cước công dân">Thẻ căn cước công dân</Radio>
                    <Radio value="Thẻ căn cước">Thẻ căn cước</Radio>
                  </Radio.Group>
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Số CMND/CCCD"
                  name="id_card_number"
                  rules={[{ required: true, message: 'Vui lòng nhập số CMND/CCCD' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={6}>
                <Form.Item
                  label="Ngày cấp"
                  name="id_card_issue_date"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày cấp' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleIdCardDatesChange}
                  />
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item label="Thời hạn">
                  <Input
                    value={idCardExpiry ? idCardExpiry.format('DD/MM/YYYY') : ''}
                    disabled
                    placeholder="Tự động tính"
                    style={{
                      color: isIdCardExpired ? 'red' : 'inherit',
                      fontWeight: isIdCardExpired ? 'bold' : 'normal'
                    }}
                  />
                  {isIdCardExpired && (
                    <div style={{ color: 'red', fontSize: 12, marginTop: 4 }}>
                      ⚠️ Đã hết hạn
                    </div>
                  )}
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item
                  label="Nơi cấp"
                  name="id_card_issue_place"
                >
                  <Input placeholder="Cục Cảnh sát ĐKQL cư trú và DLQG về dân cư" />
                </Form.Item>
              </Col>
              <Col span={6}>
                <Form.Item
                  label="Số điện thoại"
                  name="phone"
                  rules={[{ required: true, message: 'Vui lòng nhập số điện thoại' }]}
                >
                  <Input />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={16}>
                <Form.Item
                  label="Địa chỉ hiện tại"
                  name="current_address"
                  rules={[{ required: true, message: 'Vui lòng nhập địa chỉ' }]}
                >
                  <Input placeholder="Sẽ tự động điền sau khi chọn địa điểm" />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Loại cư trú"
                  name="residence_type"
                  rules={[{ required: true, message: 'Vui lòng chọn loại cư trú' }]}
                >
                  <Radio.Group>
                    <Radio value="Thường trú">Thường trú</Radio>
                    <Radio value="Tạm trú">Tạm trú</Radio>
                  </Radio.Group>
                </Form.Item>
              </Col>
            </Row>
          </Card>

          {/* Loan Info Section */}
          <Card title="Thông tin khoản vay" style={{ marginBottom: 16 }}>
            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Số tiền vay (VNĐ)"
                  name="amount"
                  rules={[{ required: true, message: 'Vui lòng nhập số tiền vay' }]}
                >
                  <InputNumber
                    style={{ width: '100%' }}
                    min={0}
                    formatter={value => `${value}`.replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                    parser={value => value.replace(/\$\s?|(,*)/g, '')}
                    onChange={handleLoanAmountChange}
                  />
                </Form.Item>
                {amountInWords && (
                  <div style={{ marginTop: -16, marginBottom: 16, color: '#666', fontSize: 12 }}>
                    Bằng chữ: {amountInWords}
                  </div>
                )}
              </Col>
              <Col span={12}>
                <Form.Item
                  label="Mục đích vay"
                  name="purpose"
                  rules={[{ required: true, message: 'Vui lòng nhập mục đích vay' }]}
                >
                  <Input.TextArea rows={2} />
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={8}>
                <Form.Item
                  label="Thời hạn vay (tháng)"
                  name="term_months"
                  initialValue={12}
                  rules={[{ required: true, message: 'Vui lòng nhập thời hạn vay' }]}
                >
                  <InputNumber
                    style={{ width: '100%' }}
                    min={1}
                    max={120}
                    onChange={handleLoanTermChange}
                  />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item label="Kỳ hạn trả nợ gốc (tháng/kỳ)">
                  <Input value={repaymentPeriod} disabled />
                </Form.Item>
              </Col>
              <Col span={8}>
                <Form.Item
                  label="Số người tạo việc làm"
                  name="employees_created"
                  rules={[{ required: true, message: 'Vui lòng chọn số người' }]}
                >
                  <Select>
                    {[1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map(num => (
                      <Select.Option key={num} value={num}>{num}</Select.Option>
                    ))}
                  </Select>
                </Form.Item>
              </Col>
            </Row>

            <Row gutter={16}>
              <Col span={12}>
                <Form.Item
                  label="Ngày giải ngân"
                  name="disbursement_date"
                  rules={[{ required: true, message: 'Vui lòng chọn ngày giải ngân' }]}
                >
                  <DatePicker
                    style={{ width: '100%' }}
                    format="DD/MM/YYYY"
                    onChange={handleDisbursementDateChange}
                  />
                </Form.Item>
              </Col>
              <Col span={12}>
                <Form.Item label="Hạn trả nợ cuối cùng">
                  <Input
                    value={finalRepaymentDate ? finalRepaymentDate.format('DD/MM/YYYY') : ''}
                    disabled
                    placeholder="Sẽ tự động tính"
                  />
                </Form.Item>
              </Col>
            </Row>
          </Card>

          <Form.Item>
            <Button type="primary" htmlType="submit" loading={loading} size="large">
              Cập nhật hợp đồng
            </Button>
          </Form.Item>
        </Form>
      </Card>
    </div>
  );
};

export default ContractEdit;

